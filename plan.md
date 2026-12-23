# Research and implementation plan

## Goal

Write histories that let a reader answer **when did a tool ship, what changed in the way people worked, and why did the next approach emerge?** Readers are humans and coding agents: they should be able to choose a tool quickly, then explore how it came about. Cover earlier roots where they explain the transition.

Keep three perspectives separate: tool selection in each topic README, narrative in history.md, and the adoption of shared formats in the [DEaC adoption matrix](topics/deac/adoption.md).

## Status

Twelve categories have a sourced selection table and history, last checked in December 2026. Development Environments as Code also has its [platform adoption matrix](topics/deac/adoption.md).

| Category                            | Selection table                              | History                                      | Done                                                                                                                                                                                                               |
| ----------------------------------- | -------------------------------------------- | -------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| IaC                                 | [19 tools](topics/iac/README.md)             | [History](topics/iac/history.md)             | Host configuration to infrastructure libraries; HashiCorp, BSL and OpenTofu; IBM; CDKTF sunset and CDK Terrain; Puppet to OpenVox; Deployment Manager’s retirement; serverless and control planes                  |
| DEaC                                | [23 tools](topics/deac/README.md)            | [History](topics/deac/history.md)            | Machines, workspaces and packages; Codenvy, Che, Red Hat and IBM; Devfile v1 to v2; Codespaces and the open specification; Gitpod to Ona and OpenAI; Dev Box and Daytona; Nix to jdix (formerly mise-pkg) and mise |
| CI/CD                               | [19 tools](topics/cicd/README.md)            | [History](topics/cicd/history.md)            | CruiseControl, Hudson and Jenkins; Cruise and GoCD; CodePipeline and Spinnaker; pipeline as code; reusable components including the GitLab CI/CD Catalog; Dagger to 1.0; Earthly and runners as a separate layer   |
| PaC                                 | [17 tools](topics/pac/README.md)             | [History](topics/pac/history.md)             | XACML and ACAL; Config rules, Sentinel and Cloud Custodian; Open Policy Agent and Rego; Kubernetes admission; configuration scanners; Zanzibar, SpiceDB and OpenFGA; Cedar, Verified Permissions and Dogwood       |
| Linters and formatters              | [25 tools](topics/linting/README.md)         | [History](topics/linting/history.md)         | lint to JSLint; ESLint absorbing JSCS and TSLint; gofmt, Prettier and Black; Ruff and Astral; Rome to Biome; Oxc, VoidZero and Cloudflare; actionlint, zizmor and jactionlint to arbitre; a table by language      |
| Web servers                         | [21 tools](topics/web-servers/README.md)     | [History](topics/web-servers/history.md)     | CERN and NCSA to Apache; event-driven servers; proxies and application servers; automatic HTTPS and Caddy; container routing; HTTP/2 and HTTP/3; the nginx and Varnish splits                                      |
| Package and toolchain managers      | [15 tools](topics/packages/README.md)        | [History](topics/packages/history.md)        | CPAN, Maven and RubyGems; npm and pip; lockfiles from Bundler to Yarn and pnpm; Cargo and Go modules; uv and Bun; left-pad, Shai-Hulud and safer install defaults                                                  |
| JavaScript bundlers and build tools | [12 tools](topics/bundling/README.md)        | [History](topics/bundling/history.md)        | Browserify and webpack; Rollup and Parcel; esbuild and unbundled development; Turbopack and Rspack; Rolldown, Vite 8 and Vite+; who funds the engines                                                              |
| Test runners                        | [14 tools](topics/testing/README.md)         | [History](topics/testing/history.md)         | xUnit; pytest and described behaviour; Jest; runners that reuse the build; Selenium, Karma, Cypress and Playwright                                                                                                 |
| Type checkers                       | [13 tools](topics/type-checking/README.md)   | [History](topics/type-checking/history.md)   | Closure Compiler, TypeScript and Flow; mypy, PEP 484 and the Typing Council; Pyright; Hack, PHPStan and Sorbet; the Go and Rust rewrites                                                                           |
| Version control and forges          | [13 tools](topics/version-control/README.md) | [History](topics/version-control/history.md) | SCCS to Subversion; BitKeeper, Git and Mercurial; pull requests; GitLab, Gogs, Gitea and Forgejo; Sapling and Jujutsu; Git 3.0                                                                                     |
| AI coding agents                    | [16 tools](topics/coding-agents/README.md)   | [History](topics/coding-agents/history.md)   | Copilot, aider and Devin; editor and terminal agents; hosted agents; MCP, AGENTS.md and Agent Skills; acquisitions and renames                                                                                     |

## Scope

The repository covers tools that developers use to build, check, configure, deliver and run software. Content management systems, forum software and online shop platforms are out of scope, including headless services such as Contentstack: they are products to build on, not tools for building. Closed-source products get a row only when they explain a turning point or are a realistic choice for the category.

## Sources

Topic pages cite official sources only: vendor and project announcements, release records, changelogs, documentation, press releases and a project’s own mailing lists or forums. Archived copies of official pages are acceptable when the original is gone. Do not link personal blog posts or essays. If no official source exists, leave the claim out or list it under remaining gaps.

## Tool selection · topics/{category}/README.md

Lead with one compact table in ascending release order. Use one row per tool and five columns. Link the date to its source.

| Date                                                                              | Tool        | Milestone                    | Generation     | Choose when                           |
| --------------------------------------------------------------------------------- | ----------- | ---------------------------- | -------------- | ------------------------------------- |
| [2026-02-18](https://github.com/open-constructs/cdk-terrain/releases/tag/v0.22.0) | CDK Terrain | First CDKTN release (0.22.0) | G3 · Libraries | Continuing an existing CDKTF codebase |

Prefer the earliest verified public release. Label a preview, announcement or GA precisely when it is the only evidence available. Keep unknown dates at the bottom. Show a transition such as G1 → G2 for tools that span generations. Use descriptive generation names so the table stands alone. Mark discontinued tools as historical and point to a successor where supported. Verify maintenance status and capabilities before recommending a tool for new projects.

## Story · topics/{category}/history.md

Organize the narrative around turning points. Follow one practical task through successive approaches. Explain what became easier, what remained difficult and why teams tried something else. Weave in the people and companies whose decisions changed the tools. Cover founding, acquisitions, licensing, stewardship and forks where they explain the outcome. Cite contemporary evidence for motives and distinguish interpretation from documented events.

For example, trace HashiCorp's decision to end CDKTF maintenance and the community's continuation as CDK Terrain. The selection table needs just two rows, both G3. The story explains why a change of steward mattered even though the programming model survived.

Keep secondary dates, diagrams, worked examples and competing interpretations here. For a company spanning multiple categories, give its full backstory one home and link to it from the other histories.
Generations are editorial interpretations, can overlap and need no universal numbering. A tool can span generations. Avoid implying that later tools displaced earlier tools or that one inspired another based on dates alone.

## Research method

Prefer original release notes, tagged changelogs, project announcements, historical documentation and papers. Next use maintainer retrospectives published by the project or company. Use background essays only to discover tools, never as citations.

Record dates as YYYY-MM-DD when supported, otherwise use the known month or year. Distinguish project start, first public build, preview, stable release, general availability, rename, open sourcing, fork and end of maintenance. A product announcement and a listing on a standard’s site are separate events. Never substitute GitHub repository creation, commit time or a retrospective publication date for a release date. If evidence conflicts, retain both claims with event labels and explain the uncertainty.

For GitHub projects inspect the release notes, then the changelog at the tag. Check older hosting locations for migrated projects. Cite stable version URLs. Record only material changes after the initial release. When a project is renamed, keep one row under the current name, give the former name and the rename date, and keep the original first-release date.

## Finish

Use the existing knowledge repositories as style references. Keep Markdown prose unwrapped. Use one formatter per file. Use `biome check .` and `scripts/check-docs.py` here; no package install is needed for these Markdown pages.

Check all relative links, inspect Mermaid rendering, verify each external source supports its specific event, and flag unresolved dates. Ensure each generation explains a tradeoff and each named core tool has a dated milestone or an explicit research gap. Keep operational workflow examples in knowledge-cicd.

## Remaining gaps

Close a gap by adding an official, dated source to the topic page.

- **IaC:** Infrastructure from Code products and agent-driven tools (no official, dated milestones verified yet); the exact Azure Resource Manager launch date in 2014; Puppet releases before “Beta Two” (2005-11-23).
- **CI/CD:** official first-release dates for CruiseControl, Travis CI, CircleCI and Buildkite (only years are verified); Hudson’s first release (official sources give 2004 only); Concourse before 0.28.0; Drone.
- **DEaC:** Codenvy’s founding and product launch; the CodeReady Workspaces 2.0 date; first-support dates for IBM Wazi Developer and Firebase Studio’s `dev.nix`; odo’s first experimental Devfile support before 2.0.0; Docker Compose’s first release before 0.3.0; DevPod’s maintenance status, as Loft Labs has not announced an end; when mise’s Nix support leaves experimental status.
- **Policy as Code:** Azure Policy and Google Cloud organization policies; general availability of AWS Config rules; Styra’s founding date and OPA’s first public announcement; whether Dogwood’s temporal policies can be analyzed like Cedar’s (reported by press, not stated in AWS documentation); Kyverno and Gatekeeper mutation milestones; approval of XACML 4.0 and ACAL 1.0.
- **Linters and formatters:** whether and when OpenAI’s acquisition of Astral closed; Rome’s first release and the founding of Rome Tools; Checkstyle 1.0 (the earliest tag is 1.1); exact dates for JSLint (2002), JSHint (2011) and clang-format (June 2013); gofmt’s first release (earliest dated mention 2009-12-09); Oxfmt 1.0; first releases of tools that appear only in the table by language.
- **Web servers:** exact dates for Tomcat 3.0 (1999), NCSA HTTPd before beta 0.3 and lighttpd before 1.0.2; first releases of Jetty and OpenResty; an official statement on HTTP/3 in lighttpd; when Caddy passed from apilayer to its present owners; Ferron 3.0, still a release candidate.
- **Package and toolchain managers:** first releases of conda (earliest on PyPI is 3.0.6, 2014-02-28) and Homebrew (only the year 2009); pnpm’s use of its npm name before 2016; whether OpenAI’s acquisition of Astral closed; when pnpm 12 becomes npm’s `latest`; Yarn 6’s stable release.
- **Bundlers:** first public announcements of Browserify, webpack and Rollup (npm publication times only); the owners of early placeholder versions of esbuild on npm; webpack 6.
- **Test runners:** JUnit before 3.4; exact dates in 2004 for Selenium and py.test; Jest’s first open-source release in 2014; first releases of Jasmine and QUnit.
- **Type checkers:** the first mypy release on PyPI under the present project (the name had another owner); which mypy 2.x release made the native parser the default; when typescript-eslint and the Vue, Svelte and Astro tools adopt the TypeScript 7.1 interface.
- **Version control and forges:** Mercurial’s first release in 2005 and exact dates for SCCS and RCS; the first general availability of GitHub’s stacked pull requests; Git 3.0.
- **AI coding agents:** first public releases of Cursor, aider and Pi before their earliest GitHub releases; AGENTS.md’s exact date in August 2025; how OpenHands continues under micro1.
- **Candidates for new categories:** containers and image builders; editors and language servers; observability; API and schema tools; documentation generators. Each needs a real choice between tools and official sources.
- **Access:** HashiCorp’s blog rate-limits automated reads (use the Wayback Machine), and CodeSandbox, Red Hat and Business Wire refuse some of them; crates.io pages need the API.

## Background essays

Four essays inspired the project and were read for discovery only: Adam Ruka on the history of infrastructure as code, Nordhero on ten years of cloud infrastructure as code, Saeed Zarinfam’s “From IaC to DEaC” and Jonas Hecht’s case for GitHub Actions. They are not cited. Findings worth keeping:

- Adam Ruka (2023) proposes four IaC generations ending in “Infrastructure from Code”; this history keeps three plus parallel lineages until dated adoption evidence supports a fourth. His and Nordhero’s classifications of Ansible conflict (declarative versus imperative).
- Nordhero (2021) dates Terraform to June 2014; the 0.1.0 tag and HashiCorp’s announcement are dated 2014-07-28.
- Jonas Hecht (2021) dates GitLab’s `include` to 11.7 in early 2019; GitLab’s documentation records 10.5 Premium (February 2018) and the free tier in 11.4. CircleCI orbs (November 2018) predate his third wave.
- Saeed Zarinfam’s DEaC article refused automated access; his talk material groups Dev Containers, Devfile, Nix and Terraform as “DEaC standards”, which the history treats as layers.
