# Type checkers — history

[All categories](../../README.md) · [Choose a tool](README.md)

Follow one function through the tools: it takes a list of prices and returns their total. Somebody calls it with a string. In a dynamic language the mistake waits until that line runs. This history is about how checkers learned to find it earlier without asking people to rewrite their programs.

## Generations

Generations are editorial, overlap, and do not imply that later tools replaced earlier ones.

| Generation                 | Representative tools             | What changed                                                          | What stayed hard                                      |
| -------------------------- | -------------------------------- | --------------------------------------------------------------------- | ----------------------------------------------------- |
| G1 · Types in comments     | Closure Compiler                 | A compiler reads types from comments in ordinary JavaScript           | Long annotations, and a tool built mainly to optimise |
| G2 · Gradual typing        | TypeScript, Flow, mypy, Sorbet   | Typed and untyped code live in one project, and types get real syntax | Checking a large project took minutes                 |
| G3 · Editor-first checkers | Pyright, Pyre                    | The checker answers while you type and checks unannotated code too    | Python checkers disagreed with each other             |
| G4 · Native checkers       | TypeScript 7, ty, Pyrefly, Zuban | Compiled, parallel checkers answer in a fraction of the time          | Tools that depended on the old internals              |

```mermaid
flowchart LR
  Hack -->|"design followed by"| Pyre
  Flow -->|"design followed by"| Pyre
  Pyre -->|"replaced by"| Pyrefly
  Pyright -->|"basis of"| Pylance
  Pyright -->|"forked as"| basedpyright
  mypy -->|"led to"| PEP484[PEP 484]
  PEP484 -->|"followed by"| Pyright
  RuffParser[Ruff’s parser] -->|"basis of new parser in"| mypy
  TS6[TypeScript 6] -->|"ported to Go as"| TS7[TypeScript 7]
```

Edges are relationships the projects document. The sections below cite them.

## JavaScript: a superset or a checker

Google’s Closure Compiler, [published on 2009-11-05](https://googlecode.blogspot.com/2009/11/introducing-closure-tools.html), was an optimiser that also checked types. Microsoft went further. TypeScript, [announced on 2012-10-01](https://web.archive.org/web/20121003001910/http://blogs.msdn.com/b/somasegar/archive/2012/10/01/typescript-javascript-development-at-application-scale.aspx) with Anders Hejlsberg, was a superset of JavaScript: existing code was already valid, and types could be added file by file. The announcement stressed the tooling that types make possible, not only the errors. [Version 1.0 followed on 2014-04-02](https://devblogs.microsoft.com/typescript/announcing-typescript-1-0/).

Facebook’s Flow, [released on 2014-11-18](https://engineering.fb.com/2014/11/18/web/flow-a-new-static-type-checker-for-javascript/), started from another assumption: most JavaScript is already implicitly typed, so a checker should infer types and treat `null` separately. TypeScript added [strict null checking in 2.0](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-2-0.html) in July 2016.

```js
// JavaScript: fails only when this line runs
export function total(prices) {
  return prices.reduce((sum, price) => sum + price, 0);
}
total("12");
```

```ts
// TypeScript: the call is reported in the editor
export function total(prices: number[]): number {
  return prices.reduce((sum, price) => sum + price, 0);
}
total("12"); // Argument of type 'string' is not assignable to 'number[]'
```

What became easier: a team could adopt types gradually, and the editor understood the code. What remained hard: libraries without types needed [separate declaration packages](https://www.typescriptlang.org/docs/handbook/declaration-files/publishing.html), and big projects waited for the compiler.

## Python: from one tool to a standard

Jukka Lehtosalo began mypy as research on a [Python variant with its own syntax](https://web.archive.org/web/20131203011516/http://mypy-lang.org/). At PyCon 2013 Guido van Rossum [persuaded him to use ordinary Python 3 annotations](https://dropbox.tech/application/our-journey-to-type-checking-4-million-lines-of-python), and later to join Dropbox. Together with Łukasz Langa they wrote [PEP 484](https://peps.python.org/pep-0484/), which gave type hints a standard meaning for Python 3.5. It promised that Python would stay dynamic and that hints would never become mandatory, “even by convention”. By 2019 Dropbox checked four million lines.

Because the meaning was a standard, others could write checkers:

- **Pyre** came from Meta’s work on [Instagram’s typed code, started in 2017](https://engineering.fb.com/2025/05/15/developer-tools/introducing-pyrefly-a-new-type-checker-and-ide-experience-for-python/) and modelled on its Hack and Flow checkers.
- **pytype** came from Google and could [infer types from bytecode](https://github.com/google/pytype). That design later made new typing features hard to support, and Google stopped at Python 3.12.
- **Pyright** came from Microsoft [in March 2019](https://github.com/microsoft/pyright/releases/tag/1.0.0). It is a [“lazy” evaluator](https://github.com/microsoft/pyright/blob/main/docs/mypy-comparison.md) that computes only the types it is asked about, so it can serve an editor. It also checks functions without annotations, which mypy skips by default. Microsoft built [Pylance](https://devblogs.microsoft.com/python/announcing-pylance-fast-feature-rich-language-support-for-python-in-visual-studio-code/) on it in 2020.

Several checkers meant several opinions. [PEP 729](https://peps.python.org/pep-0729/), accepted on 2023-11-20, created a Typing Council that maintains one specification and a conformance test suite.

What became easier: a library could publish types once for every checker. What remained hard: speed. Mypy is written in Python, and even its [incremental mode](https://dropbox.tech/application/our-journey-to-type-checking-4-million-lines-of-python) and compiled builds took patience on large projects.

## Other languages

Facebook gave PHP types with [Hack](https://engineering.fb.com/2014/03/20/developer-tools/hack-a-new-programming-language-for-hhvm/) in March 2014. [PHPStan](https://phpstan.org/blog/find-bugs-in-your-code-without-writing-tests) brought checking to ordinary PHP in 2016. Stripe [open-sourced Sorbet](https://sorbet.org/blog/2019/06/20/open-sourcing-sorbet) for Ruby in June 2019, and Ruby 3.0 [added its own type language, RBS](https://www.ruby-lang.org/en/news/2020/12/25/ruby-3-0-0-released/), in 2020.

## Native checkers

On 2025-03-11 Microsoft [announced a port of TypeScript to Go](https://devblogs.microsoft.com/typescript/typescript-native-port/) that was about ten times faster. It moved the existing code to a new language instead of designing a new checker. The change reached users in three steps:

| Date       | Event                                                                                                                                                                        |
| ---------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 2026-03-23 | [TypeScript 6.0](https://devblogs.microsoft.com/typescript/announcing-typescript-6-0/), intended as the last release in JavaScript, prepares projects for the move           |
| 2026-07-08 | [TypeScript 7.0](https://devblogs.microsoft.com/typescript/announcing-typescript-7-0/) ships the Go version, without a programming interface                                 |
| 2026-12-17 | [TypeScript 7.1](https://devblogs.microsoft.com/typescript/announcing-typescript-7-1/) adds a new interface, and content mappers for file types such as `.vue` and `.svelte` |

Python’s checkers moved to Rust at the same time. Meta [announced Pyrefly on 2025-05-15](https://engineering.fb.com/2025/05/15/developer-tools/introducing-pyrefly-a-new-type-checker-and-ide-experience-for-python/) to replace Pyre, and called it [ready for production a year later](https://pyrefly.org/blog/v1.0/), when Instagram already used it by default. Astral published [ty as an alpha in May 2025](https://github.com/astral-sh/ty/releases/tag/0.0.0-alpha.2), a [beta on 2025-12-16](https://astral.sh/blog/ty) and [1.0 on 2026-12-01](https://astral.sh/blog/ty-1.0). Zuban, by the author of Jedi, aims at [mypy compatibility](https://github.com/zubanls/zuban), and [chose the AGPL](https://zubanls.com/blog/) in September 2025 once free rivals had appeared.

mypy did not stand still. [Version 2.0 arrived in May 2026](https://pypi.org/project/mypy/2.0.0/), and later releases [adopted a native parser based on Ruff’s](https://mypy.readthedocs.io/en/stable/changelog.html) and parallel checking. Astral’s own figures for repositories created in the last year still put [mypy first, at 62.9%](https://astral.sh/blog/ty-1.0).

What became easier: a full check can run on every save. What remains hard: agreement. The checkers share a specification but still differ where it is silent, and only the author knows whether a `number` is a price or a quantity.
