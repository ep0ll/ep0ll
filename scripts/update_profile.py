#!/usr/bin/env python3
"""Refresh ep0ll's profile README from public GitHub data."""
import datetime as dt
import json
import os
import pathlib
import urllib.error
import urllib.parse
import urllib.request

USER = "ep0ll"
ROOT = pathlib.Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
HISTORY = ROOT / "data" / "growth.json"
TOKEN = os.getenv("GH_TOKEN") or os.getenv("GH_PROFILE_TOKEN") or os.getenv("GITHUB_TOKEN")
API = "https://api.github.com"
HEADERS = {"Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28", "User-Agent": "ep0ll-profile-updater"}
if TOKEN:
    HEADERS["Authorization"] = f"Bearer {TOKEN}"

def get(url):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=30) as response:
        return json.loads(response.read().decode())

def rest(path):
    return get(API + path)

def section(text, name, body):
    start, end = f"<!--START_SECTION:{name}-->", f"<!--END_SECTION:{name}-->"
    if start not in text or end not in text:
        raise RuntimeError(f"Missing markers for {name}")
    before, rest_text = text.split(start, 1)
    _, after = rest_text.split(end, 1)
    return before + start + "\n" + body.strip() + "\n" + end + after

def link(url, label):
    return f"[{label}]({url})"

def pinned_repositories():
    if not TOKEN:
        return []
    query = """query($login:String!) { user(login:$login) { pinnedItems(first:6, types:REPOSITORY) { nodes { ... on Repository { name nameWithOwner description url stargazerCount primaryLanguage { name } } } } } }"""
    payload = json.dumps({"query": query, "variables": {"login": USER}}).encode()
    req = urllib.request.Request("https://api.github.com/graphql", data=payload, headers={**HEADERS, "Content-Type":"application/json"})
    with urllib.request.urlopen(req, timeout=30) as response:
        result = json.loads(response.read().decode())
    if result.get("errors"):
        raise RuntimeError("GitHub GraphQL pinned repository query failed: " + str(result["errors"]))
    return result["data"]["user"]["pinnedItems"]["nodes"]

def merged_external_prs():
    q = urllib.parse.quote(f"author:{USER} is:pr is:merged")
    items = rest(f"/search/issues?q={q}&sort=updated&order=desc&per_page=100")["items"]
    rows = []
    for item in items:
        repo_url = item.get("repository_url", "")
        owner = repo_url.rsplit("/", 2)[-2] if repo_url else ""
        if owner.lower() == USER.lower():
            continue
        rows.append((item, repo_url))
    lines = []
    for item, repo_url in rows[:12]:
        repo = repo_url.split("/repos/")[-1] if "/repos/" in repo_url else repo_url
        lines.append(f"- {link(item['html_url'], item['title'])} · `{repo}`")
    if not lines:
        return "_No merged pull requests in external repositories were found in the latest search window._"
    return "\n".join(lines) + f"\n\n<sub>Showing up to 12 of {len(rows)} results returned by GitHub search.</sub>"

def recent_activity():
    events = rest(f"/users/{USER}/events/public?per_page=100")
    lines = []
    labels = {
        "PushEvent": "Pushed commits",
        "PullRequestEvent": "Pull request activity",
        "IssuesEvent": "Issue activity",
        "IssueCommentEvent": "Commented on an issue or PR",
        "CreateEvent": "Created a branch, tag or repository",
        "ReleaseEvent": "Published a release",
        "PublicEvent": "Made a repository public",
    }
    for event in events:
        kind = event.get("type")
        if kind not in labels:
            continue
        repo = event.get("repo", {}).get("name", "")
        payload = event.get("payload", {})
        detail = labels[kind]
        if kind == "PushEvent":
            count = len(payload.get("commits", []))
            detail += f" ({count} commit{'s' if count != 1 else ''})"
        elif kind == "PullRequestEvent":
            pr = payload.get("pull_request", {})
            detail = f"{payload.get('action', 'updated').capitalize()} PR: {pr.get('title', 'pull request')}"
        elif kind == "ReleaseEvent":
            detail = f"Released {payload.get('release', {}).get('tag_name', 'a version')}"
        url = f"https://github.com/{repo}"
        when = event.get("created_at", "")[:10]
        lines.append(f"- {when} · {detail} in {link(url, repo)}")
        if len(lines) == 8:
            break
    return "\n".join(lines) if lines else "_No recent public events are available from GitHub yet._"

def growth_snapshot(pr_count):
    user = rest(f"/users/{USER}")
    repos = []
    for page in range(1, 4):
        batch = rest(f"/users/{USER}/repos?type=owner&per_page=100&page={page}&sort=updated")
        repos.extend(batch)
        if len(batch) < 100:
            break
    repos = [r for r in repos if not r.get("fork")]
    stars = sum(r.get("stargazers_count", 0) for r in repos)
    forks = sum(r.get("forks_count", 0) for r in repos)
    now = dt.datetime.now(dt.timezone.utc)
    month = now.strftime("%Y-%m")
    HISTORY.parent.mkdir(parents=True, exist_ok=True)
    try:
        history = json.loads(HISTORY.read_text())
    except (FileNotFoundError, json.JSONDecodeError):
        history = []
    snapshot = {"month": month, "public_repositories": user.get("public_repos", 0),
                "owned_nonfork_repositories": len(repos), "stars_on_owned_nonfork_repositories": stars,
                "forks_on_owned_nonfork_repositories": forks, "followers": user.get("followers", 0),
                "merged_external_prs_seen": pr_count}
    if history and history[-1].get("month") == month:
        history[-1] = snapshot
    else:
        history.append(snapshot)
    HISTORY.write_text(json.dumps(history, indent=2) + "\n")
    lines = ["| Month | Public repos | Stars* | Forks* | Followers | External merged PRs** |",
             "|---|---:|---:|---:|---:|---:|"]
    for row in history[-12:]:
        lines.append(f"| {row['month']} | {row['public_repositories']} | {row['stars_on_owned_nonfork_repositories']} | {row['forks_on_owned_nonfork_repositories']} | {row['followers']} | {row['merged_external_prs_seen']} |")
    lines += ["", "<sub>* Stars and forks summed across non-fork repositories owned by this account. ** GitHub search result count at snapshot time, not a lifetime audited total.</sub>"]
    return "\n".join(lines)

def main():
    text = README.read_text()
    pinned = pinned_repositories()
    if pinned:
        lines = []
        for repo in pinned:
            desc = repo.get("description") or "No description provided."
            lang = repo.get("primaryLanguage") or {}
            meta = f" · {lang['name']}" if lang.get("name") else ""
            lines.append(f"- **{link(repo['url'], repo['nameWithOwner'])}** — {desc}{meta} · ★ {repo['stargazerCount']}")
        pinned_body = "\n".join(lines)
    else:
        pinned_body = "_Pinned repositories could not be read. Add a personal access token with the `read:user` scope as the `GH_PROFILE_TOKEN` repository secret._"
    q = urllib.parse.quote(f"author:{USER} is:pr is:merged")
    search = rest(f"/search/issues?q={q}&per_page=1")
    prs_body = merged_external_prs()
    activity_body = recent_activity()
    growth_body = growth_snapshot(search.get("total_count", 0))
    for name, body in [("pinned", pinned_body), ("merged_prs", prs_body),
                       ("activity", activity_body), ("growth", growth_body)]:
        text = section(text, name, body)
    stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    text = text.replace("<!--LAST_UPDATED-->not yet generated<!--LAST_UPDATED-->",
                        f"<!--LAST_UPDATED-->{stamp}<!--LAST_UPDATED-->")
    import re
    text = re.sub(r"<!--LAST_UPDATED-->.*?<!--LAST_UPDATED-->",
                  f"<!--LAST_UPDATED-->{stamp}<!--LAST_UPDATED-->", text)
    README.write_text(text)

if __name__ == "__main__":
    main()
