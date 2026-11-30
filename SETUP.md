# Profile automation setup

The public profile repository is `ep0ll/ep0ll`. Its README is the profile page GitHub displays.

## One-time setup

1. In GitHub, open **Settings → Developer settings → Personal access tokens** and create a fine-grained or classic token that can read your public profile and public repository data. For a classic token, grant `read:user`; no write permission is needed for the updater.
2. In `ep0ll/ep0ll`, open **Settings → Secrets and variables → Actions → New repository secret**.
3. Name it `GH_PROFILE_TOKEN` and paste the token. This is used for GraphQL's pinned repository query. Never put the token in README, code, or commits.
4. Open **Actions → Refresh GitHub profile → Run workflow** once. The workflow also runs daily.

The workflow uses the repository's built-in `GITHUB_TOKEN` to commit generated changes. The personal token is read-only and is used only to query pinned repositories.

## What updates automatically

- The six repositories pinned on your GitHub profile, with description, primary language and stars.
- Recent merged PRs authored by you in repositories owned by other accounts.
- A compact list of recent public GitHub events.
- Monthly snapshots of public repository count, stars, forks, followers and the count of merged external PRs returned by GitHub search.

## What you should curate manually

- Your short introduction, interests and social links in `README.md`.
- The six pinned repositories on your GitHub profile (GitHub → Your profile → Customize your pins).
- The projects that best represent your current direction. The automation reports public signals; it cannot judge project quality, impact, maintainership or what you learned.

## Growth data and limitations

Snapshots are stored in `data/growth.json` and the latest 12 months are shown. History begins with the first successful run; it is not retroactive. GitHub's public Events API has a limited recent-event window, and search results can be capped or delayed. The merged PR list is a rolling recent list, not a complete permanent ledger. Do not treat stars or activity volume as a measure of engineering ability.

## Updating a specific project

Edit that project's own README, description, topics, releases and changelog as appropriate. The profile README automatically reflects the six repos you pin, but it does not rewrite individual project repositories. To make a project stand out, pin it on your profile and maintain a concise project README with: problem, why it exists, architecture, key decisions, demo, setup, status and meaningful milestones.

## Files

- `README.md`: public profile page and manually curated narrative.
- `scripts/update_profile.py`: read-only GitHub data collector and README renderer.
- `.github/workflows/update-profile.yml`: daily and manual automation.
- `data/growth.json`: monthly growth history.
