# Linters and formatters — history

[All categories](../../README.md) · [Choose a tool](README.md)

Follow one pull request through the tools. It contains an unused variable and indentation that does not match the rest of the file. A linter reports code that is probably wrong. A formatter rewrites layout without changing meaning. For decades one tool, or one reviewer, tried to do both. This history is about how the two jobs separated, and how fast native tools later put them back into one binary without mixing them up again.

## Generations

Generations are editorial, overlap, and do not imply that later tools replaced earlier ones.

| Generation                             | Representative tools                              | What changed                                                                      | What stayed hard                                                              |
| -------------------------------------- | ------------------------------------------------- | --------------------------------------------------------------------------------- | ----------------------------------------------------------------------------- |
| G1 · Checkers                          | lint, Checkstyle, JSLint, Pylint                  | A separate program reports suspicious code the compiler accepts                   | The author’s rules, or long configuration files; findings were fixed by hand  |
| G2 · Pluggable linters                 | Flake8, RuboCop, ESLint, Stylelint, golangci-lint | Anyone can add rules, and a project shares its rule set as a package              | Style debates moved into configuration, and plugins slowed large repositories |
| G3 · Opinionated formatters            | gofmt, clang-format, Prettier, Black, rustfmt     | The tool prints the whole file in one style, so layout leaves code review         | Two tools parse every file, and their rules can conflict                      |
| G4 · Native toolchains                 | Ruff, Biome, Oxlint, Oxfmt                        | Compiled tools share one parser for linting and formatting, and run on every save | Existing plugins need a new home, and few organisations own the tools         |
| Parallel · Script and workflow linters | ShellCheck, actionlint, zizmor, arbitre           | Scripts and CI workflows get the same checks as application code                  | Problems that depend on the hosted platform only show up at run time          |

```mermaid
flowchart LR
  JSLint -->|"forked 2011"| JSHint
  JSCS -->|"team joined, 2016"| ESLint
  TSLint -->|"deprecated in favour of"| ESLint
  TSESLint[typescript-eslint] -->|"plugin for"| ESLint
  Flake8 -->|"rules reimplemented by"| Ruff
  Black -->|"output matched by"| Ruff
  Rome -->|"forked 2023"| Biome
  Prettier -->|"output matched by"| Biome
  Prettier -->|"output matched by"| Oxfmt
  ESLint -->|"rules reimplemented by"| Oxlint
  actionlint -->|"forked 2026"| jactionlint
  jactionlint -->|"renamed, rewritten in Rust, 2026"| arbitre
  zizmor -->|"audits followed by"| arbitre
  ShellCheck -->|"checks run steps for"| arbitre
```

Edges are relationships the projects document, not inferences from dates. The sections below cite them; [arbitre’s README](https://github.com/jdx/arbitre) names actionlint, zizmor and ShellCheck.

## Checkers: is this code suspicious?

Early C compilers accepted a great deal of doubtful code. Dennis Ritchie recalled that Steve Johnson [adapted his portable C compiler to produce lint](https://www.nokia.com/bell-labs/about/dennis-m-ritchie/chist.html), “which scanned a set of files and remarked on dubious constructions”. It also compared function calls with definitions across source files, which separate compilation could not do. Johnson’s paper appeared in the Seventh Edition Unix manual in 1979, and the tool’s name became the name of the category.

Later languages got their own checkers. Checkstyle’s repository starts with [1.1, tagged on 2001-06-22](https://github.com/checkstyle/checkstyle/releases/tag/release1_1), and checked Java against a coding standard. [Pylint 0.1 followed on 2003-05-19](https://pylint.readthedocs.io/en/latest/whatsnew/0/0.x.html), from the company Logilab. Douglas Crockford’s [JSLint became public in 2002](https://jshint.com/relicensing-2020/) for a language with no compile step to catch mistakes.

JSLint also showed the limit of the model. ESLint’s maintainers later wrote that it [“heavily encoded its author’s formatting preferences into the tool”](https://eslint.org/blog/2023/10/deprecating-formatting-rules/). In 2011 another developer [published a modified version as JSHint](https://jshint.com/relicensing-2020/) and accepted outside contributions. JSHint inherited JSLint’s licence, with its clause that the software “shall be used for Good, not Evil”, and only finished replacing it in August 2020.

What became easier: a machine found the unused variable before a reviewer did. What remained hard: a team that disagreed with a rule could turn it off or fork the tool, but not easily write its own.

## Pluggable linters: whose rules are they?

Nicholas C. Zakas [created ESLint in June 2013](https://eslint.org/docs/latest/about/). The project states its purpose plainly: “The primary reason ESLint was created was to allow developers to create their own linting rules.” Built-in rules use the same interface as plugin rules. [Version 0.0.4 was tagged on 2013-07-04](https://github.com/eslint/eslint/releases/tag/v0.0.4). Other languages had taken similar routes: [Flake8](https://pypi.org/project/flake8/0.1/) reached PyPI in 2010 and [RuboCop](https://rubygems.org/gems/rubocop/versions/0.0.0) reached RubyGems in 2012.

Two JavaScript rivals ended up in ESLint:

- **JSCS** codified style guides and could fix code. Its team [joined ESLint on 2016-04-14](https://eslint.org/blog/2016/04/welcoming-jscs-to-eslint/), and JSCS 3.0.0, released the same day, was its last major version.
- **TSLint**, from Palantir, linted TypeScript separately. In January 2019 the TypeScript team [said it would adopt ESLint and improve its TypeScript support](https://github.com/microsoft/TypeScript/issues/29288), and ESLint [announced that James Henry would work with that team](https://eslint.org/blog/2019/01/future-typescript-eslint/) on what became typescript-eslint. In February 2019 Palantir [published its roadmap for deprecating TSLint](https://github.com/palantir/tslint/issues/4534); the repository was archived on 2021-03-25.

Go took a different path to the same place. Instead of one linter with plugins, [golangci-lint](https://golangci-lint.run/) runs many independent linters in parallel and merges their output. It now includes more than a hundred. Google’s own golint is [deprecated and frozen](https://github.com/golang/lint).

What became easier: a framework or company could ship its conventions as a package. What remained hard: layout. Pluggable linters collected hundreds of spacing rules, and every team had to choose among them.

## Opinionated formatters: stop discussing layout

Pretty-printers are old; the [`indent` command appeared in 4.2BSD](https://man.freebsd.org/cgi/man.cgi?query=indent). What changed was the attitude to options. Go shipped a formatter from its first months: the release notes of [2009-12-09](https://go.dev/doc/devel/weekly) already use gofmt to rewrite programs for a language change. It offers no style settings. The Go blog listed the benefit as [“uncontroversial: never have a debate about spacing or brace position ever again!”](https://go.dev/blog/gofmt)

[clang-format](https://releases.llvm.org/3.3/tools/clang/docs/ClangFormat.html), documented as a standalone tool in LLVM 3.3 (June 2013), lets a project pick a predefined style and adjust it. Prettier went the other way for JavaScript. [Version 1.0 on 2017-04-13](https://prettier.io/blog/2017/04/13/1.0.0) described the method: parse the code to a syntax tree, then print the tree again within a line length, whatever the original layout. Its documentation says that [“by far the biggest reason for adopting Prettier is to stop all the on-going debates over styles”](https://prettier.io/docs/why-prettier). [Black](https://black.readthedocs.io/en/stable/change_log.html) brought the approach to Python on 2018-03-14, and Rust made it a toolchain default when [Clippy and Rustfmt both reached 1.0 with Rust 1.31](https://blog.rust-lang.org/2018/12/06/Rust-1.31-and-rust-2018/) on 2018-12-06.

The same change, seen by each kind of tool:

```text
// Submitted: the layout is inconsistent, and `total` is never used.
export function price(items){
    const total = 0
  return items.map(i=>i.price).reduce((a,b)=>a+b,0)
}
```

```js
// After a formatter: the layout is settled. The unused variable is still there.
export function price(items) {
  const total = 0;
  return items.map((i) => i.price).reduce((a, b) => a + b, 0);
}
```

Only the linter reports `total`, and only a person can decide whether to delete it or use it.

### Linters hand over layout

Running a linter with spacing rules next to a formatter meant two tools with opinions about the same characters. The linters gave way:

| Date       | Event                                                                                                                                                                                              |
| ---------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 2023-02-09 | [Stylelint 15.0.0](https://stylelint.io/changelog/) deprecates [76 stylistic rules](https://stylelint.io/migration-guide/to-15/), and removes them in 16.0.0                                       |
| 2023-10-26 | ESLint [announces the deprecation of its core formatting rules](https://eslint.org/blog/2023/10/deprecating-formatting-rules/) from 8.53.0: “We recommend you use a source code formatter instead” |
| 2023-12-25 | typescript-eslint [deprecates its formatting rules](https://typescript-eslint.io/blog/deprecating-formatting-rules/) in 6.16.0                                                                     |

ESLint gave its reasons: nearly 300 core rules, a stream of requests whenever syntax changed, and rules that clashed with each other. The [ESLint Stylistic](https://eslint.style/) project took over the formatting rules for teams that still want them.

```js
// Before: .eslintrc.js mixes bugs and layout
module.exports = {
  extends: "eslint:recommended",
  rules: {
    "no-unused-vars": "error",
    indent: ["error", 2],
    semi: ["error", "always"],
    "arrow-spacing": "error",
  },
};
```

```js
// After: eslint.config.js keeps the bugs; `prettier --check .` owns the layout
import js from "@eslint/js";

export default [js.configs.recommended];
```

What became easier: layout stopped appearing in reviews. What remained hard: two or more tools now parsed every file, and large repositories waited for them. Shopify told the Oxlint team that its [ESLint run took 75 CI minutes](https://oxc.rs/blog/2023-12-12-announcing-oxlint).

## Native toolchains: one fast binary

### Python: Ruff and Astral

Ruff [appeared on PyPI on 2022-08-27](https://pypi.org/project/ruff/0.0.13/). Charlie Marsh wrote it in Rust [“to test a theory: that Python tooling could be much, much faster”](https://astral.sh/blog/announcing-astral-the-company-behind-ruff), and founded Astral, announced on 2023-04-18, to continue it. Ruff did not ask Python teams to learn new rules. It reimplemented those of Flake8, its popular plugins, isort and others. On 2023-10-24 it [added a formatter in beta](https://astral.sh/blog/the-ruff-formatter) that aimed to match Black; Astral claimed more than 99.9% compatibility and over 30 times Black’s speed.

```toml
# Before: three tools, three places to configure them (Flake8 needs its own file)
[tool.black]
line-length = 100

[tool.isort]
profile = "black"
line_length = 100
```

```toml
# After: `ruff check` and `ruff format` share one section
[tool.ruff]
line-length = 100

[tool.ruff.lint]
extend-select = ["I"] # import sorting, formerly isort
```

OpenAI [announced on 2026-03-19 that it would acquire Astral](https://openai.com/index/openai-to-acquire-astral/) for its Codex team, and Astral said [OpenAI would keep supporting the open-source tools after closing](https://astral.sh/blog/openai). Neither company has published a closing announcement that this history could find. Ruff’s licence [gained an OpenAI copyright notice on 2026-12-02](https://github.com/astral-sh/ruff/pull/31284), and releases continue.

### JavaScript: from Rome to Biome

Rome set out to replace the separate linters, formatters and bundlers of the web with one toolchain. It began as a Meta open-source project written in TypeScript; its creator, Sebastian McKenzie, later founded Rome Tools Inc. to continue it. In September 2021 the team [decided to rewrite it in Rust](https://web.archive.org/web/20230103070108/https://rome.tools/blog/2021/09/21/rome-will-be-rewritten-in-rust/).

The company did not survive, and all its employees were laid off. The remaining maintainers had no access to the package registries or the website, so on 2023-08-29 they [announced Biome as “the official fork of Rome”](https://biomejs.dev/blog/announcing-biome/), led by the same people. In November 2023 the Biome formatter [claimed the bounty of a public challenge](https://biomejs.dev/blog/biome-wins-prettier-challenge/) to match Prettier’s output, reporting over 96% compatibility for JavaScript, TypeScript and JSX. [Biome 2.0 on 2025-06-17](https://biomejs.dev/blog/biome-v2/) added lint rules that use type information without running the TypeScript compiler, and [Biome 2.6 on 2026-10-15](https://biomejs.dev/blog/biome-v2-6/) added Markdown, YAML and SCSS.

### JavaScript: Oxc, VoidZero and Cloudflare

The Oxc project built separate tools on one shared parser. [Oxlint became generally available on 2023-12-12](https://oxc.rs/blog/2023-12-12-announcing-oxlint), at first as a fast pass to run before ESLint rather than instead of it. Evan You [announced VoidZero on 2024-10-01](https://voidzero.dev/posts/announcing-voidzero-inc) to build a unified JavaScript toolchain, with Oxc as its base. [Oxlint 1.0 followed on 2025-06-10](https://oxc.rs/blog/2025-06-10-oxlint-stable), claiming 50 to 100 times ESLint’s speed. In 2026 it gained [support for ESLint-compatible JavaScript plugins, in alpha](https://oxc.rs/blog/2026-03-11-oxlint-js-plugins-alpha), and [stable type-aware rules](https://oxc.rs/blog/2026-07-22-type-aware-linting-stable). Oxfmt, its Prettier-compatible formatter, reached [alpha on 2025-12-01](https://oxc.rs/blog/2025-12-01-oxfmt-alpha) and [beta on 2026-02-24](https://oxc.rs/blog/2026-02-24-oxfmt-beta).

VoidZero [announced on 2026-06-04 that it was joining Cloudflare](https://voidzero.dev/posts/voidzero-cloudflare). You wrote that monetizing open-source tooling had “proven to be quite challenging”. Both companies said the projects would [stay open source and vendor-agnostic](https://blog.cloudflare.com/voidzero-joins-cloudflare).

ESLint took another direction. It set out to lint any language, with official support for [JSON and Markdown in October 2024](https://eslint.org/blog/2024/10/eslint-json-markdown-support/) and [CSS in February 2025](https://eslint.org/blog/2025/02/eslint-css-support/).

What became easier: linting and formatting became fast enough to run on every save and commit, often from one configuration file. What remains hard: rules written for the older tools have to be ported or run through a compatibility layer. Ownership is concentrated too. Of the three main native toolchains, one is a community fork of a company’s abandoned project, one belongs to Cloudflare, and OpenAI has agreed to buy the third.

## Scripts and workflows get linters

Shell scripts and CI files often have no tests, and a mistake shows up only when they run. Vidar Holen’s [ShellCheck](https://github.com/koalaman/shellcheck), [first released as 0.1.0 on 2013-07-23](https://github.com/koalaman/shellcheck/blob/master/CHANGELOG.md), explains quoting and portability mistakes in shell scripts. When [pipelines moved into repository files](../cicd/history.md#pipelines-enter-version-control), those files needed the same help.

[actionlint 1.0.0](https://github.com/rhysd/actionlint/releases/tag/v1.0.0) was released on 2021-06-16. It [checks GitHub Actions workflows](https://github.com/rhysd/actionlint) for syntax errors, wrong expression types and bad action inputs, and runs ShellCheck on the scripts inside them. [zizmor 0.1.0](https://github.com/zizmorcore/zizmor/releases/tag/v0.1.0) followed on 2024-10-27. [William Woodruff’s tool](https://docs.zizmor.sh/) asks a different question of the same files: can an outsider use this workflow to run code or steal a token?

In October 2026 the mise author jdx forked actionlint. The [first release under the name jactionlint, 1.8.0 on 2026-10-05](https://github.com/jdx/arbitre/releases/tag/v1.8.0), added opt-in policy rules and newer workflow syntax. [Version 2.0.0](https://github.com/jdx/arbitre/releases/tag/v2.0.0), four days later, added security rules, and [2.5.0 on 2026-11-05](https://github.com/jdx/arbitre/releases/tag/v2.5.0) could run a workflow’s jobs locally in an operating-system sandbox. [Version 3.0.0 on 2026-12-17](https://github.com/jdx/arbitre/releases/tag/v3.0.0) renamed the project arbitre, [French for referee](https://arbitre.jdx.dev/v3-migration), and rewrote it from Go to Rust while keeping its rule IDs, messages and exit codes.

```yaml
# Valid YAML, but wrong in three ways
on:
  push:
    branch: main # unknown key: should be "branches"
jobs:
  greet:
    runs-on: ubuntu-latest
    steps:
      - run: echo "${{ github.event.head_commit.message }}" # script injection
      - run: echo "${{ matrix.os }}" # no matrix is defined
```

```yaml
# Fixed: the untrusted message reaches the shell as data, not as code
on:
  push:
    branches: [main]
permissions: {}
jobs:
  greet:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - run: echo "$MESSAGE"
        env:
          MESSAGE: ${{ github.event.head_commit.message }}
```

What became easier: a typo or an injection is reported before the push. What remains hard: whether a workflow works still depends on GitHub’s runners, permissions and secrets, which a local check can only approximate. Scanners for infrastructure files are a related line with its own story in [Policy as Code](../pac/history.md#configuration-scanners).
