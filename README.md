<div align="center">

# Sai Kiran Maggidi

**I build developer tools and infrastructure, and explore how programming languages and systems work under the hood.**

[GitHub](https://github.com/ep0ll) · [LinkedIn](https://www.linkedin.com/in/wygin) · [X](https://x.com/wygininc)

![Profile views](https://komarev.com/ghpvc/?username=ep0ll&label=PROFILE%20VIEWS&color=0e75b6&style=flat-square)
[![Followers](https://img.shields.io/github/followers/ep0ll?label=FOLLOWERS&style=flat-square&logo=github)](https://github.com/ep0ll?tab=followers)
[![Public repositories](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fapi.github.com%2Fusers%2Fep0ll&query=%24.public_repos&label=PUBLIC%20REPOS&style=flat-square&logo=github)](https://github.com/ep0ll?tab=repositories)
[![External merged PRs](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fapi.github.com%2Fsearch%2Fissues%3Fq%3Dauthor%253Aep0ll%2Bis%253Apr%2Bis%253Amerged%2B-user%253Aep0ll%2B-org%253Adexnore&query=%24.total_count&label=EXTERNAL%20MERGED%20PRS&style=flat-square&logo=github)](https://github.com/pulls?q=is%3Apr+is%3Amerged+author%3Aep0ll+-user%3Aep0ll+-org%3Adexnore)

</div>

---

## About

I'm interested in the layers that make software work: language syntax and semantics, type systems, interpreters, runtimes, build engines, containers and operating-system primitives. I enjoy reading implementation code, understanding the design trade-offs, and turning that understanding into practical developer tools.

My work sits around two connected areas:

- **Programming-language infrastructure** — parsers, ASTs, type checking, interpreters, evaluation models and runtime design.
- **Developer and systems infrastructure** — BuildKit, container image builds, Linux isolation, reproducible environments and composable tooling.

## Current work

### [gointerp](https://github.com/ep0ll/gointerp) — Go AST interpreter

Building an interpreter that uses the Go toolchain's parser, package loader and `go/types` for syntax and semantic analysis, then evaluates checked Go syntax through a typed runtime.

**Focus:** runtime values and conversions, package loading, expressions/statements, function calls, native bindings and progressively broader Go language behavior.

[![Stars](https://img.shields.io/github/stars/ep0ll/gointerp?style=flat-square)](https://github.com/ep0ll/gointerp/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/ep0ll/gointerp?style=flat-square)](https://github.com/ep0ll/gointerp/commits)

### [nix-expr-lang](https://github.com/ep0ll/nix-expr-lang) — Embeddable Nix expression interpreter in Rust

Developing a library-first Nix expression evaluator with lazy evaluation, memoized thunks, lexical closures and a host boundary for imports and native functions.

**Focus:** language semantics, call-by-need evaluation, embedding, and explicit control over filesystem/network-facing host capabilities.

[![Stars](https://img.shields.io/github/stars/ep0ll/nix-expr-lang?style=flat-square)](https://github.com/ep0ll/nix-expr-lang/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/ep0ll/nix-expr-lang?style=flat-square)](https://github.com/ep0ll/nix-expr-lang/commits)

### [dexnore/dexfile](https://github.com/dexnore/dexfile) — A more expressive BuildKit frontend

Dexfile extends Dockerfile with higher-level build logic while retaining Dockerfile compatibility. It targets the complexity that otherwise gets pushed into shell scripts and CI configuration.

**Problem it addresses:** making container builds more modular, conditional, reusable and maintainable, with BuildKit's caching and execution model.

[![Stars](https://img.shields.io/github/stars/dexnore/dexfile?style=flat-square)](https://github.com/dexnore/dexfile/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/dexnore/dexfile?style=flat-square)](https://github.com/dexnore/dexfile/commits)

### [ep0ll/lumet](https://github.com/ep0ll/lumet) — Go APIs for BuildKit-oriented builds

Lumet explores a structured Go interface for Dockerfile-style instructions and BuildKit frontend integration.

**Problem it addresses:** giving Go programs typed, composable build instructions instead of relying on hand-assembled Dockerfile strings and custom frontend plumbing.

[![Stars](https://img.shields.io/github/stars/ep0ll/lumet?style=flat-square)](https://github.com/ep0ll/lumet/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/ep0ll/lumet?style=flat-square)](https://github.com/ep0ll/lumet/commits)

## Current exploration

Alongside those repositories, I'm actively digging into:

- **Go internals:** `go/ast`, `go/types`, package loading, type identity, interface satisfaction, conversions, generics and runtime evaluation.
- **Interpreter architecture:** tree-walk evaluators, environments/scopes, call frames, native function bridges, reflection and compatibility with Go semantics.
- **Language implementation in Rust:** translating language-tooling concepts and designing parsers, evaluators and runtime abstractions in Rust.
- **Execution isolation:** Linux namespaces, filesystem/network boundaries, DNS-aware egress restrictions and safer execution of user-provided code.
- **Build systems:** BuildKit frontends, build graphs, cache behavior, OCI image formats and reproducible container builds.

These are areas I'm exploring and prototyping; the repositories above are the concrete public projects.

## Open-source contributions

This section is intentionally scoped to **merged pull requests authored by me** in repositories outside my personal account and outside the `dexnore` organization. It excludes PRs in my own repositories and repositories belonging to my organization.

[![External merged PRs](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fapi.github.com%2Fsearch%2Fissues%3Fq%3Dauthor%253Aep0ll%2Bis%253Apr%2Bis%253Amerged%2B-user%253Aep0ll%2B-org%253Adexnore&query=%24.total_count&label=MERGED%20EXTERNAL%20PRS&style=flat-square)](https://github.com/pulls?q=is%3Apr+is%3Amerged+author%3Aep0ll+-user%3Aep0ll+-org%3Adexnore)

**[Browse the live filtered list of merged external PRs →](https://github.com/pulls?q=is%3Apr+is%3Amerged+author%3Aep0ll+-user%3Aep0ll+-org%3Adexnore)**

A few examples:
- [Kubernetes ExternalDNS — align AWS record updates with record ownership](https://github.com/kubernetes-sigs/external-dns/pull/6897)
- [Moby BuildKit — add Dexfile to the BuildKit README](https://github.com/moby/buildkit/pull/6812)
- [Buildpacks Pack — builder environment configuration](https://github.com/buildpacks/pack/pull/1926)
- [Buildpacks Docs — document builder environment configuration](https://github.com/buildpacks/docs/pull/622)

## Interests & technologies

**Languages and language tooling**  
Go · Rust · ASTs · parsers · type systems · interpreters · lazy evaluation

**Systems and infrastructure**  
Linux · containers · namespaces · BuildKit · OCI · Dockerfile frontends · Nix

**Engineering interests**  
Runtime design · sandboxing · developer tooling · reproducible builds · open source

## GitHub overview

[![GitHub stats](https://github-readme-stats.vercel.app/api?username=ep0ll&show_icons=true&hide_border=true&include_all_commits=true)](https://github.com/ep0ll)
[![Top languages](https://github-readme-stats.vercel.app/api/top-langs/?username=ep0ll&layout=compact&hide_border=true&langs_count=8)](https://github.com/ep0ll?tab=repositories)

[![Contribution graph](https://github-readme-activity-graph.vercel.app/graph?username=ep0ll&hide_border=true&area=true&custom_title=GitHub%20contribution%20activity)](https://github.com/ep0ll)

---

<div align="center">
<sub>Profile counters and repository badges are served by external image/API providers. GitHub caches README images, so counts may update with a short delay. No scheduled workflow rewrites this README.</sub>
</div>
