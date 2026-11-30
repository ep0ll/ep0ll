#!/usr/bin/env python3
"""Build ep0ll's profile README from GitHub's public API."""
from __future__ import annotations

import datetime as dt
import html
import json
import os
import pathlib
import re
import urllib.error
import urllib.parse
import urllib.request

USER = "ep0ll"
ROOT = pathlib.Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
DATA = ROOT / "data"
GROWTH_FILE = DATA / "growth.json"
PR_LEDGER = DATA / "merged_prs.json"
TOKEN = os.getenv("GH_TOKEN") or os.getenv("GH_PROFILE_TOKEN") or os.getenv("GITHUB_TOKEN")
API = "https://api.github.com"
HEADERS = {
    "Accept": "application/vnd.github+json",
    "X-GitHub-Api-Version": "2022-11-28",
    "User-Agent": "ep0ll-profile-readme",
}
if TOKEN:
    HEADERS["Authorization"] = f"Bearer {TOKEN}"


def request_json(url: str, payload: dict | None = None):
    data = json.dumps(payload).encode() if payload is not None else None
    headers = dict(HEADERS)
    if data is not None:
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers)
    with urllib.request.urlopen(req, timeout=45) as response:
        return json.loads(response.read().decode("utf-8"))


def api(path: str):
    return request_json(API + path)


def read_json(path: pathlib.Path, fallback):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        return fallback


def write_json(path: pathlib.Path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def replace_section(document: str, name: str, body: str) -> str:
    start = f"<!--START_SECTION:{name}-->"
    end = f"<!--END_SECTION:{name}-->"
    pattern = re.compile(re.escape(start) + r".*?" + re.escape(end), re.S)
    replacement = start + "\n" + body.strip() + "\n" + end
    updated, count = pattern.subn(lambda _: replacement, document, count=1)
    if count != 1:
        raise RuntimeError(f"README section markers missing or duplicated: {name}")
    return updated


def safe_text(value) -> str:
    return html.escape(str(value or "").replace("\r", " ").replace("\n", " ").strip())


def markdown_link(url: str, label: str) -> str:
    label = label.replace("[", "\\[").replace("]", "\\]")
    return f"[{label}]({url})"


def pinned_repositories():
    # GitHub's GraphQL API is the authoritative source for profile pins.
    query = """query($login:String!) {
      user(login:$login) {
        pinnedItems(first:6, types:REPOSITORY) {
          nodes {
            ... on Repository {
              nameWithOwner url description stargazerCount fork
              isPrivate primaryLanguage { name }
            }
          }
        }
      }
    }"""
    try:
        result = request_json("https://api.github.com/graphql", {
            "query": query, "variables": {"login": USER}
        })
        if result.get("errors"):
            raise RuntimeError(str(result["errors"]))
        nodes = result["data"]["user"]["pinnedItems"]["nodes"]
        return [r for r in nodes if not r.get("isPrivate")], True
    except Exception as exc:
        print(f"GraphQL pins unavailable; using public-project fallback: {exc}")

    # Fallback still shows useful projects rather than an empty/placeholder section.
    repos = []
    for page in range(1, 4):
        batch = api(f"/users/{USER}/repos?type=owner&per_page=100&page={page}&sort=pushed")
        repos.extend(batch)
        if len(batch) < 100:
            break
    public_owned = [r for r in repos if not r.get("private") and not r.get("fork") and r.get("full_name", "").lower() != f"{USER}/{USER}"]
    public_owned.sort(
        key=lambda r: (
            r.get("stargazers_count", 0),
            r.get("pushed_at") or "",
        ),
        reverse=True,
    )
    return public_owned[:6], False


def render_projects(repos, exact_pins: bool) -> str:
    if not repos:
        return (
            "_No public repositories are currently pinned. "
            "[Choose up to six projects in GitHub's Customize your pins](https://github.com/ep0ll?tab=repositories)._"
        )
    lines = []
    for repo in repos:
        full_name = repo.get("nameWithOwner") or repo.get("full_name") or repo.get("name")
        url = repo.get("html_url") or repo.get("url") or f"https://github.com/{full_name}"
        description = safe_text(repo.get("description")) or "A public project from my GitHub workspace."
        stars = repo.get("stargazerCount", repo.get("stargazers_count", 0))
        language = (repo.get("primaryLanguage") or {}).get("name") or repo.get("language")
        language_badge = f" · `{safe_text(language)}`" if language else ""
        lines.append(
            f"- **{markdown_link(url, full_name)}** — {description} "
            f"· ⭐ {stars}{language_badge}"
        )
    note = (
        "<sub>These are the repositories pinned on my GitHub profile.</sub>"
        if exact_pins
        else "<sub>GitHub's pin query was unavailable, so these are the strongest public, non-fork projects by stars and recent activity. The section switches to your exact pins when GraphQL access is available.</sub>"
    )
    return "\n".join(lines) + "\n\n" + note


def collect_merged_prs():
    # Search API is capped at 1,000 results; persist a ledger so older discoveries
    # remain visible even after they fall outside the rolling search window.
    q = urllib.parse.quote(f"author:{USER} is:pr is:merged")
    found = {}
    total = 0
    for page in range(1, 11):
        result = api(f"/search/issues?q={q}&sort=updated&order=desc&per_page=100&page={page}")
        if page == 1:
            total = result.get("total_count", 0)
        items = result.get("items", [])
        if not items:
            break
        for item in items:
            repo_api = item.get("repository_url", "")
            parts = repo_api.rstrip("/").split("/")
            owner = parts[-2] if len(parts) >= 2 else ""
            if owner.lower() == USER.lower():
                continue
            url = item.get("html_url") or item.get("url")
            if not url:
                continue
            found[url] = {
                "url": url,
                "title": item.get("title") or "Merged pull request",
                "repo": "/".join(parts[-2:]) if len(parts) >= 2 else "external repository",
                "updated_at": item.get("updated_at"),
            }
        if len(items) < 100:
            break

    ledger = read_json(PR_LEDGER, {"items": []})
    merged = {item["url"]: item for item in ledger.get("items", []) if item.get("url")}
    merged.update(found)
    all_items = sorted(
        merged.values(),
        key=lambda item: item.get("updated_at") or "",
        reverse=True,
    )
    write_json(PR_LEDGER, {"items": all_items, "last_synced": dt.datetime.now(dt.timezone.utc).isoformat()})
    return all_items, total


def render_prs(items, total_count):
    if not items:
        return (
            "_No merged pull requests in external repositories were returned by GitHub search yet. "
            "[Browse my public pull requests](https://github.com/pulls?q=is%3Apr+author%3Aep0ll)._"
        )
    lines = []
    for item in items[:15]:
        lines.append(
            f"- {markdown_link(item['url'], item['title'])} "
            f"— `{safe_text(item.get('repo'))}`"
        )
    lines.append("")
    lines.append(
        f"<sub>{len(items)} external merged PRs tracked in this profile ledger. "
        f"GitHub's search currently reports {total_count} merged PRs authored by me across all repositories; "
        "the ledger excludes repositories owned by ep0ll and preserves previously discovered entries.</sub>"
    )
    return "\n".join(lines)


def collect_activity():
    events = []
    try:
        events = api(f"/users/{USER}/events/public?per_page=100")
    except Exception as exc:
        print(f"Public events unavailable: {exc}")

    labels = {
        "PushEvent": "Pushed code",
        "PullRequestEvent": "Pull request",
        "IssuesEvent": "Issue",
        "IssueCommentEvent": "Comment",
        "CreateEvent": "Created a branch, tag or repository",
        "ReleaseEvent": "Published a release",
        "PublicEvent": "Made a repository public",
    }
    rows = []
    seen = set()
    for event in events:
        kind = event.get("type")
        if kind not in labels:
            continue
        payload = event.get("payload") or {}
        repo = (event.get("repo") or {}).get("name", "")
        when = (event.get("created_at") or "")[:10]
        url = f"https://github.com/{repo}"
        detail = labels[kind]
        if kind == "PushEvent":
            head = payload.get("head")
            if head:
                url = f"https://github.com/{repo}/commit/{head}"
            size = payload.get("size")
            if size:
                detail += f" ({size} commit{'s' if size != 1 else ''})"
        elif kind == "PullRequestEvent":
            pr = payload.get("pull_request") or {}
            detail = f"{str(payload.get('action') or 'updated').capitalize()} PR: {pr.get('title') or 'pull request'}"
            url = pr.get("html_url") or url
        elif kind in ("IssuesEvent", "IssueCommentEvent"):
            issue = payload.get("issue") or {}
            detail = ("Commented on" if kind == "IssueCommentEvent" else "Issue") + f": {issue.get('title') or 'issue'}"
            url = issue.get("html_url") or url
        elif kind == "ReleaseEvent":
            release = payload.get("release") or {}
            detail = f"Released {release.get('tag_name') or 'a version'}"
            url = release.get("html_url") or url
        key = (when, url, detail)
        if key in seen:
            continue
        seen.add(key)
        rows.append(f"- {when} · {safe_text(detail)} in {markdown_link(url, repo or 'GitHub')}")
        if len(rows) == 8:
            break

    if not rows:
        # The public event stream can be empty or delayed. Fall back to indexed commits.
        try:
            q = urllib.parse.quote(f"author:{USER}")
            commits = api(f"/search/commits?q={q}&sort=committer-date&order=desc&per_page=8")
            for commit in commits.get("items", []):
                repo = (commit.get("repository") or {}).get("full_name", "")
                message = (commit.get("commit", {}).get("message") or "Updated code").splitlines()[0]
                date = (commit.get("commit", {}).get("committer") or {}).get("date", "")[:10]
                url = commit.get("html_url") or f"https://github.com/{repo}"
                rows.append(f"- {date} · {safe_text(message)} in {markdown_link(url, repo or 'GitHub')}")
        except Exception as exc:
            print(f"Commit search fallback unavailable: {exc}")

    if not rows:
        return (
            "GitHub's public activity feed is currently quiet or delayed. "
            "[View the live contribution timeline](https://github.com/ep0ll?tab=overview)."
        )
    return "\n".join(rows)


def collect_growth(pr_count: int):
    user = api(f"/users/{USER}")
    repos = []
    for page in range(1, 4):
        batch = api(f"/users/{USER}/repos?type=owner&per_page=100&page={page}&sort=pushed")
        repos.extend(batch)
        if len(batch) < 100:
            break
    owned = [r for r in repos if not r.get("fork")]
    public_repos = user.get("public_repos", len(repos))
    stars = sum(r.get("stargazers_count", 0) for r in owned)
    forks = sum(r.get("forks_count", 0) for r in owned)
    now = dt.datetime.now(dt.timezone.utc)
    month = now.strftime("%Y-%m")
    history = read_json(GROWTH_FILE, [])
    snapshot = {
        "month": month,
        "public_repositories": public_repos,
        "owned_nonfork_repositories": len(owned),
        "stars": stars,
        "forks": forks,
        "followers": user.get("followers", 0),
        "following": user.get("following", 0),
        "external_merged_prs_tracked": pr_count,
    }
    if history and history[-1].get("month") == month:
        history[-1] = snapshot
    else:
        history.append(snapshot)
    history = history[-24:]
    write_json(GROWTH_FILE, history)
    return snapshot, history


def render_growth(snapshot, history):
    lines = [
        f"![Followers](https://img.shields.io/github/followers/{USER}?label=followers&logo=github&style=flat-square)",
        f"![Public repositories](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fapi.github.com%2Fusers%2F{USER}&query=%24.public_repos&label=public%20repos&logo=github&style=flat-square)",
        f"![External PRs](https://img.shields.io/badge/external%20merged%20PRs-{snapshot['external_merged_prs_tracked']}-blue?style=flat-square)",
        "",
        f"**Current snapshot ({snapshot['month']})**",
        "",
        "| Public repos | Owned projects (excluding forks) | Stars on owned projects | Forks | Followers | External merged PRs tracked |",
        "|---:|---:|---:|---:|---:|---:|",
        f"| {snapshot['public_repositories']} | {snapshot['owned_nonfork_repositories']} | {snapshot['stars']} | {snapshot['forks']} | {snapshot['followers']} | {snapshot['external_merged_prs_tracked']} |",
        "",
        "### Monthly history",
        "",
        "| Month | Public repos | Stars | Forks | Followers | External PRs |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for row in history:
        lines.append(
            f"| {row['month']} | {row['public_repositories']} | {row['stars']} | "
            f"{row['forks']} | {row['followers']} | {row['external_merged_prs_tracked']} |"
        )
    lines += [
        "",
        "<sub>Snapshots are updated daily within the current month and retained month by month. "
        "The first snapshot establishes the baseline; the history grows from that point onward. "
        "Stars and forks are summed across non-fork repositories owned by this account.</sub>",
    ]
    return "\n".join(lines)


def render_stats():
    return "\n".join([
        f"[![GitHub followers](https://img.shields.io/github/followers/{USER}?style=social)](https://github.com/{USER}?tab=followers)",
        f"[![GitHub repositories](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fapi.github.com%2Fusers%2F{USER}&query=%24.public_repos&label=public%20repositories&logo=github)](https://github.com/{USER}?tab=repositories)",
        f"[![Profile views](https://komarev.com/ghpvc/?username={USER}&style=flat-square&color=blue)](https://github.com/{USER})",
    ])


def main():
    document = README.read_text(encoding="utf-8")
    projects, exact_pins = pinned_repositories()
    prs, search_total = collect_merged_prs()
    activity = collect_activity()
    snapshot, history = collect_growth(len(prs))

    sections = {
        "stats": render_stats(),
        "pinned": render_projects(projects, exact_pins),
        "merged_prs": render_prs(prs, search_total),
        "activity": activity,
        "growth": render_growth(snapshot, history),
    }
    for name, body in sections.items():
        document = replace_section(document, name, body)

    stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    document = re.sub(
        r"<!--LAST_UPDATED-->.*?<!--LAST_UPDATED-->",
        f"<!--LAST_UPDATED-->{stamp}<!--LAST_UPDATED-->",
        document,
        count=1,
    )
    README.write_text(document, encoding="utf-8")


if __name__ == "__main__":
    main()
