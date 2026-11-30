<div align="center">

# Sai Kiran Maggidi

**I build developer infrastructure and explore the machinery beneath software.**

[GitHub](https://github.com/ep0ll) · [LinkedIn](https://www.linkedin.com/in/wygin) · [X](https://x.com/wygininc)

[![Followers](https://img.shields.io/github/followers/ep0ll?style=flat-square&logo=github)](https://github.com/ep0ll?tab=followers)
[![Public repositories](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fapi.github.com%2Fusers%2Fep0ll&query=%24.public_repos&label=public%20repos&logo=github&style=flat-square)](https://github.com/ep0ll?tab=repositories)
[![Profile views](https://komarev.com/ghpvc/?username=ep0ll&style=flat-square&color=blue)](https://github.com/ep0ll)
[![External merged PRs](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fapi.github.com%2Fsearch%2Fissues%3Fq%3Dauthor%253Aep0ll%2Bis%253Apr%2Bis%253Amerged%2B-user%253Aep0ll%2B-user%253Adexnore&query=%24.total_count&label=external%20merged%20PRs&logo=github&style=flat-square)](https://github.com/pulls?q=is%3Apr+is%3Amerged+author%3Aep0ll+-user%3Aep0ll+-user%3Adexnore)

</div>

---

## About

I like understanding systems from their source code outward: how parsers, type systems, interpreters, build engines, runtimes and operating-system primitives fit together. I then build tools and contribute fixes that turn that understanding into useful software.

## Featured projects

These are the two repositories I have pinned on my GitHub profile. Repository facts such as stars, language and last commit are loaded from live badge endpoints; the project summaries explain the problem each project addresses.

### [dexnore/dexfile](https://github.com/dexnore/dexfile)

**A BuildKit frontend that extends Dockerfile with a more expressive build language.**

Dockerfiles are good at describing sequential image builds, but complex build pipelines often end up scattering conditionals, reusable logic and orchestration across shell scripts and CI configuration. Dexfile keeps the build definition close to the image itself while adding higher-level constructs such as conditional execution, imports, functions, loops and process/build operations.

- **Problem it solves:** makes complex, reusable and conditional container builds easier to express and maintain without replacing the Dockerfile foundation.
- **Core technology:** Dockerfile syntax, BuildKit frontend, container image build graph.
- **Key capabilities:** conditional stages, reusable/imported build logic, cache-aware builds, multiple outputs and rootless execution.

[![Stars](https://img.shields.io/github/stars/dexnore/dexfile?style=flat-square&logo=github)](https://github.com/dexnore/dexfile/stargazers)
[![Forks](https://img.shields.io/github/forks/dexnore/dexfile?style=flat-square&logo=github)](https://github.com/dexnore/dexfile/network/members)
[![Language](https://img.shields.io/github/languages/top/dexnore/dexfile?style=flat-square)](https://github.com/dexnore/dexfile)
[![Last commit](https://img.shields.io/github/last-commit/dexnore/dexfile?style=flat-square)](https://github.com/dexnore/dexfile/commits)

### [ep0ll/lumet](https://github.com/ep0ll/lumet)

**A Go-based BuildKit frontend/toolkit for working with Dockerfile-style build instructions.**

Lumet builds on the BuildKit and Dexfile ecosystem and exposes build instructions as structured Go APIs, rather than requiring every integration to assemble raw Dockerfile text. Its codebase includes Dockerfile instruction types/handlers and a BuildKit frontend entry point.

- **Problem it solves:** provides a programmatic Go surface for composing and integrating container build instructions with BuildKit, reducing the need to hand-build Dockerfile strings and frontend plumbing.
- **Core technology:** Go, BuildKit gateway/frontend APIs, Dexfile and OCI/container image libraries.
- **Key capabilities:** typed instruction representations, handler-based instruction application and BuildKit frontend integration.

[![Stars](https://img.shields.io/github/stars/ep0ll/lumet?style=flat-square&logo=github)](https://github.com/ep0ll/lumet/stargazers)
[![Forks](https://img.shields.io/github/forks/ep0ll/lumet?style=flat-square&logo=github)](https://github.com/ep0ll/lumet/network/members)
[![Language](https://img.shields.io/github/languages/top/ep0ll/lumet?style=flat-square)](https://github.com/ep0ll/lumet)
[![Last commit](https://img.shields.io/github/last-commit/ep0ll/lumet?style=flat-square)](https://github.com/ep0ll/lumet/commits)

## Open-source activity

Only **merged pull requests authored by `ep0ll`** in repositories outside my personal account and the `dexnore` organization belong here. This intentionally excludes my own repositories and projects under my own organization.

[![External merged PRs](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fapi.github.com%2Fsearch%2Fissues%3Fq%3Dauthor%253Aep0ll%2Bis%253Apr%2Bis%253Amerged%2B-user%253Aep0ll%2B-user%253Adexnore&query=%24.total_count&label=merged%20external%20PRs&logo=github&style=flat-square)](https://github.com/pulls?q=is%3Apr+is%3Amerged+author%3Aep0ll+-user%3Aep0ll+-user%3Adexnore)

**[View the live, filtered list of merged external PRs →](https://github.com/pulls?q=is%3Apr+is%3Amerged+author%3Aep0ll+-user%3Aep0ll+-user%3Adexnore)**

## Interests & technical focus

My current public project signals point toward:

- **Programming languages:** Go, language tooling, ASTs, type systems, interpreters and evaluation.
- **Build and container infrastructure:** BuildKit, Dockerfile frontends, OCI images, build graphs and caching.
- **Systems engineering:** Linux, containers, runtime behavior and reproducible tooling.
- **Developer infrastructure:** CI/CD, composable tools and open-source engineering.

The language distribution below is generated from my public GitHub repositories and changes as those repositories change.

[![Top languages](https://github-readme-stats.vercel.app/api/top-langs/?username=ep0ll&layout=compact&hide_border=true&langs_count=8)](https://github.com/ep0ll?tab=repositories)

## GitHub overview

[![GitHub stats](https://github-readme-stats.vercel.app/api?username=ep0ll&show_icons=true&hide_border=true&include_all_commits=true)](https://github.com/ep0ll)
[![Contribution graph](https://github-readme-activity-graph.vercel.app/graph?username=ep0ll&hide_border=true&area=true&custom_title=GitHub%20activity)](https://github.com/ep0ll)

---

<div align="center">
<sub>Live badges and cards are fetched by their image/API providers when GitHub renders this README. No scheduled workflow or README rewrite is required.</sub>
</div>
