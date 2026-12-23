# Package and toolchain managers — history

[All categories](../../README.md) · [Choose a tool](README.md)

Follow one dependency through the tools: a small library that your project needs, which itself needs three others. Somebody has to find it, fetch the right version, do the same for its dependencies, and get the same result on the next machine. Each generation automated one more of those steps, and each made it easier to depend on people you have never met.

## Generations

Generations are editorial, overlap, and do not imply that later tools replaced earlier ones.

| Generation                  | Representative tools          | What changed                                                               | What stayed hard                                              |
| --------------------------- | ----------------------------- | -------------------------------------------------------------------------- | ------------------------------------------------------------- |
| G1 · Archives               | CPAN                          | One mirrored place to find a language’s libraries                          | Choosing versions that work together                          |
| G2 · Registries and clients | Maven, RubyGems, pip, npm     | A client reads declared dependencies and fetches them transitively         | Two installs on two days could differ                         |
| G3 · Lockfiles              | Bundler, Composer, Yarn, pnpm | The exact resolved versions are committed with the code                    | Interpreters, builds and tests still needed other tools       |
| G4 · One project tool       | Cargo, Go modules, Poetry     | One command owns the manifest, the lockfile and often the build            | Speed in large projects, and trust in the packages themselves |
| G5 · Native clients         | uv, Bun, pnpm 12              | Compiled clients install in a fraction of the time and manage runtimes too | Supply-chain attacks, and concentrated ownership              |

```mermaid
flowchart LR
  Bundler -->|"inspired"| Composer
  npm -->|"inspired"| Composer
  Bundler -->|"tradition followed by"| Cargo
  npm -->|"tradition followed by"| Cargo
  Cargo -->|"approach tried in"| Dep
  Dep -->|"reconsidered as"| GoModules[Go modules]
  Cargo -->|"named as model"| uv
  Rye -->|"succeeded by"| uv
```

Edges are relationships the projects document. The sections below cite them.

## Archives and registries

[CPAN has been online since October 1995](https://www.cpan.org/). It gave Perl one mirrored archive that anyone could search and contribute to. The next step was a client that could read what a project needs.

Maven came from a build problem. Its author was [tired of maintaining several nearly identical builds](https://maven.apache.org/background/history-of-maven.html) in Apache’s Turbine project, and imported the first prototype in August 2001. Projects inherited a common model and fetched libraries from a shared repository. [Maven 1.0 followed on 2004-07-13](https://maven.apache.org/docs/history.html). RubyGems appeared in the same year; [its earliest listed version is from 2004-12-07](https://rubygems.org/gems/rubygems-update/versions).

Python’s client, Ian Bicking’s pip, [reached PyPI as 0.2 on 2008-10-28](https://pypi.org/project/pip/0.2/). Isaac Schlueter tagged [npm 0.0.1 on 2010-01-13](https://github.com/npm/npm/tree/v0.0.1), describing it as “a little package manager for the Node javascript library”. [npm 1.0](https://nodejs.org/en/blog/npm/npm-1-0-released) nested each package’s dependencies inside it, so two versions of one library could coexist, and [Node.js 0.6.3 bundled npm](https://nodejs.org/en/blog/release/v0.6.3) on 2011-11-25.

What became easier: adding a library became one command. What remained hard: a manifest with version ranges could resolve differently tomorrow.

## Lockfiles: the same install everywhere

Bundler answered this for Ruby by [tracking the exact gems and versions a project needs](https://bundler.io/). Composer brought the idea to PHP and says it is [“strongly inspired by node's npm and ruby's bundler”](https://getcomposer.org/doc/00-intro.md).

JavaScript took longer. Facebook found that npm [installed dependencies non-deterministically](https://engineering.fb.com/2016/10/11/web/yarn-a-new-package-manager-for-javascript/), and released Yarn on 2016-10-11 with Exponent, Google and Tilde. Its lockfile gave every machine the same tree. [npm 5.0.0](https://github.com/npm/npm/releases/tag/v5.0.0) created `package-lock.json` automatically on 2017-05-26.

pnpm looked at a different cost. A hundred projects using one library meant [a hundred copies on disk](https://pnpm.io/motivation), and a flat `node_modules` let code import packages it never declared. pnpm keeps files once in a content-addressable store and links only the declared dependencies.

```json
// package.json declares a range
{ "dependencies": { "left-pad": "^1.3.0" } }
```

```yaml
# pnpm-lock.yaml records the result, with a checksum
packages:
  left-pad@1.3.0:
    resolution: { integrity: sha512-… }
```

What became easier: an install could be repeated and reviewed. What remained hard: a project still combined separate tools for the language version, the build and publishing.

## One project tool

Cargo made this the default for a whole language. The [crates.io announcement of 2014-11-20](https://blog.rust-lang.org/2014/11/20/Cargo/) says Carl Lerche and Yehuda Katz designed it in “the tradition of successes like Bundler and NPM”, and that it manages the entire build. [rustup](https://blog.rust-lang.org/2016/05/13/rustup/) handled the other half, the compiler versions and targets.

Go tried Cargo’s approach and then left it. The team built Dep with a manifest, a lockfile and a solver, but [Russ Cox’s proposal of March 2018](https://go.dev/blog/versioning-proposal) argued for changing details of that plan. [Go 1.11 added preliminary module support](https://go.dev/doc/go1.11), and [Go 1.16 enabled it by default](https://go.dev/doc/go1.16). Since Go 1.13 a [public mirror and checksum database](https://go.dev/blog/module-mirror-launch) are used by default, so a deleted or altered release can be noticed.

Python got standard pieces rather than one tool. [PEP 518](https://peps.python.org/pep-0518/) introduced `pyproject.toml`, [Poetry](https://python-poetry.org/history/) built a project workflow around it from 2018, and pip [switched to a new dependency resolver by default in 20.3](https://pyfound.blogspot.com/2020/11/pip-20-3-new-resolver.html) on 2020-11-30. A shared lockfile format, [PEP 751](https://peps.python.org/pep-0751/), was accepted on 2025-03-31.

## Native clients

Astral [announced uv on 2024-02-15](https://astral.sh/blog/uv) as a drop-in replacement for pip and pip-tools, and as a step towards “Cargo for Python”. It took over Rye, Armin Ronacher’s experiment with the same goal. On 2024-08-20 uv [grew into project, tool and Python management](https://astral.sh/blog/uv-unified-python-packaging).

```bash
# Before: one tool per step
pyenv install 3.14 && python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt && pytest
```

```bash
# After: uv installs Python, the environment and the locked packages first
uv run pytest
```

JavaScript followed. [Bun 1.0](https://bun.com/blog/bun-v1.0) offered an npm-compatible package manager inside a runtime on 2023-09-08. Yarn’s maintainer [announced a Rust port in January 2026](https://yarnpkg.com/blog/2026-01-28-yarn-6-preview), still a preview, and [pnpm 12 shipped as a Rust rewrite](https://pnpm.io/blog/releases/12.0) on 2026-08-26.

## Who runs the registry, and who can publish

On 2016-03-22 a developer [unpublished 273 npm packages after a dispute over a name](https://blog.npmjs.org/post/141577284765/kik-left-pad-and-npm). One was left-pad. npm saw hundreds of failures a minute, many in projects that only depended on it indirectly. A registry had become infrastructure, and [GitHub agreed to acquire npm](https://github.blog/news-insights/company-news/npm-is-joining-github/) on 2020-03-16.

The harder problem was publishing rights. On 2025-09-14 GitHub was told of [Shai-Hulud, a self-replicating worm](https://github.blog/security/supply-chain-security/our-plan-for-a-more-secure-npm-supply-chain/) that spread through compromised maintainer accounts and post-install scripts. The defences changed the defaults:

| Date       | Event                                                                                                                                                                               |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 2023-04-20 | PyPI introduces [trusted publishers](https://blog.pypi.org/posts/2023-04-20-introducing-trusted-publishers/): short-lived identity instead of a token                               |
| 2025-01-07 | pnpm 10 [stops running dependencies’ install scripts](https://github.com/pnpm/pnpm/releases/tag/v10.0.0) by default                                                                 |
| 2025-07-31 | [npm trusted publishing](https://github.blog/changelog/2025-07-31-npm-trusted-publishing-with-oidc-is-generally-available/) becomes generally available                             |
| 2025-09-12 | pnpm 10.16 adds [a minimum release age](https://pnpm.io/blog/releases/10.16)                                                                                                        |
| 2026-04-28 | pnpm 11 [turns a one-day minimum age on by default](https://pnpm.io/blog/releases/11.0)                                                                                             |
| 2026-07-08 | [npm 12](https://github.com/npm/cli/releases/tag/v12.0.0) requires [install scripts to be allowed](https://github.blog/changelog/2026-06-09-upcoming-breaking-changes-for-npm-v12/) |

Ownership concentrated as well. [Anthropic acquired Bun](https://bun.com/blog/bun-joins-anthropic) in December 2025, and [OpenAI announced that it would acquire Astral](https://openai.com/index/openai-to-acquire-astral/) in March 2026. [The linter history](../linting/history.md#python-ruff-and-astral) follows Astral further. Both keep their open-source licences.

What became easier: installs are fast, repeatable and safer by default. What remains hard: every dependency is still a decision to trust someone, and a lockfile only makes that decision repeatable.
