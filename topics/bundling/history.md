# JavaScript bundlers and build tools — history

[All categories](../../README.md) · [Choose a tool](README.md)

Follow one `import` statement through the tools. The browser needs a file; the developer wrote a hundred small ones. For years a bundler had to turn the hundred into one before anything appeared on screen. This history is about why that was necessary, how one tool stopped doing it during development, and why it is now starting again.

## Generations

Generations are editorial, overlap, and do not imply that later tools replaced earlier ones.

| Generation                                        | Representative tools                                  | What changed                                                 | What stayed hard                                    |
| ------------------------------------------------- | ----------------------------------------------------- | ------------------------------------------------------------ | --------------------------------------------------- |
| G1 · Module bundlers                              | Browserify, webpack                                   | Code written as modules runs in a browser that has none      | Every asset type and target needed configuration    |
| G2 · Configurable and zero-configuration bundlers | webpack 4 and 5, Rollup, Parcel                       | Unused code is dropped, and good defaults replace long files | JavaScript tools became slow on large projects      |
| G3 · Native bundlers                              | esbuild, Turbopack, Rspack, Vite’s development server | Compiled tools, or no bundling at all while developing       | Development and production could behave differently |
| G4 · Unified toolchains                           | Rolldown, Vite 8, Vite+, Bun                          | One engine for development, production, tests and libraries  | A few companies own the engines                     |

```mermaid
flowchart LR
  webpack -->|"creator leads"| Turbopack
  webpack -->|"interface kept by"| Rspack
  Rollup -->|"plugin interface extended by"| Vite
  esbuild -->|"used until version 8 by"| Vite
  Rollup -->|"interface kept by"| Rolldown
  Rolldown -->|"replaces both in"| Vite8[Vite 8]
  tsup -->|"users pointed to"| tsdown
  Rolldown -->|"wrapped by"| tsdown
  Vite8 -->|"combined in"| VitePlus["Vite+"]
```

Edges are relationships the projects document. The sections below cite them.

## Modules without browser support

Browsers loaded scripts, and every script shared one global scope. Node.js had `require`, but [no browser supported it](https://webpack.js.org/concepts/why-webpack/). [Browserify](https://registry.npmjs.org/browserify) appeared on npm on 2011-02-03 and made Node’s module style work in a browser. [webpack](https://registry.npmjs.org/webpack) followed on 2012-03-11 and treated images, fonts and stylesheets as modules too.

What became easier: a web application could be written in small files and use npm packages. What remained hard: the build was now a program of its own, with loaders, plugins and long configuration.

## Less code, less configuration

JavaScript gained its own modules in [ECMAScript 2015](https://262.ecma-international.org/6.0/). Because `import` is static, a tool can see what is never used. [Rollup](https://registry.npmjs.org/rollup), first published on 2015-05-14, made that its purpose and called it [tree-shaking](https://rollupjs.org/introduction/).

[Parcel 1.0](https://registry.npmjs.org/parcel-bundler) arrived on 2017-12-05 with [zero configuration as its philosophy](https://parceljs.org/blog/v2/). webpack 4 [added sensible defaults](https://web.archive.org/web/20190124203326/https://medium.com/webpack/webpack-4-released-today-6cdb994702d4) in 2018. [webpack 5](https://webpack.js.org/blog/2020-10-10-webpack-5-release/) brought a persistent cache and Module Federation, which lets separately built applications share code at run time.

What became easier: small projects started without a build expert. What remained hard: waiting. ByteDance said many of its applications took [20 to 30 minutes to build](https://rspack.rs/blog/announcing-0-1).

## Two answers to slow builds

**Compile the tool.** [esbuild](https://registry.npmjs.org/esbuild) became usable from npm in April 2020. Evan Wallace’s explanation is that it is [written in Go, runs in parallel and compiles to native code](https://esbuild.github.io/faq/), while a JavaScript bundler has to be warmed up again on each run.

**Do less.** Evan You’s Vite [started as a hacky prototype](https://vite.dev/blog/announcing-vite2) that served Vue components over the browser’s own modules. During development it bundles only the dependencies and sends each source file when the browser asks. [Version 2.0 on 2021-02-16](https://vite.dev/blog/announcing-vite2) became independent of any framework and adopted Rollup’s plugin interface.

```js
// Before: webpack.config.js names a loader for each kind of file
module.exports = {
  entry: "./src/main.tsx",
  module: {
    rules: [
      { test: /\.tsx?$/, use: "ts-loader" },
      { test: /\.css$/, use: ["style-loader", "css-loader"] },
    ],
  },
};
```

```js
// After: vite.config.js; TypeScript and CSS need no setting
import react from "@vitejs/plugin-react";

export default { plugins: [react()] };
```

webpack’s users got two Rust successors. [Turbopack](https://vercel.com/blog/turbopack), announced on 2022-10-25, is led by webpack’s creator Tobias Koppers and replaces its design; it became [the default in Next.js 16](https://nextjs.org/blog/next-16) on 2025-10-21. ByteDance’s [Rspack](https://rspack.rs/blog/announcing-0-1), announced on 2023-03-06, keeps webpack’s interface, so an existing project can move with most of its plugins. webpack itself continues, with [version 6 planned](https://webpack.js.org/blog/2026-02-04-roadmap-2026/).

What became easier: the development server started at once. What remained hard: Vite used esbuild while developing and Rollup for production, with [two plugin systems and glue code between them](https://vite.dev/blog/announcing-vite8).

## One engine again

VoidZero, [founded by Evan You](https://voidzero.dev/posts/announcing-voidzero-inc), built Rolldown to replace both. It is written in Rust and keeps Rollup’s plugin interface. The [road took two years](https://voidzero.dev/posts/announcing-rolldown-1-0):

| Date       | Event                                                                                                                                     |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------- |
| 2024-04-01 | First public [Rolldown release, 0.10.0](https://github.com/rolldown/rolldown/releases/tag/v0.10.0)                                        |
| 2025-12-03 | [Vite 8 beta](https://vite.dev/blog/announcing-vite8-beta) uses it by default                                                             |
| 2026-03-12 | [Vite 8.0](https://vite.dev/blog/announcing-vite8) ships with Rolldown as its single bundler                                              |
| 2026-05    | [Rolldown 1.0](https://voidzero.dev/posts/announcing-rolldown-1-0)                                                                        |
| 2026-06-23 | [Vite 8.1](https://vite.dev/blog/announcing-vite8-1) adds an experimental bundled development mode                                        |
| 2026-09-28 | [Vite+ 1.0](https://voidzero.dev/posts/announcing-vite-plus-1-0) puts Vite, Vitest, Oxlint, Oxfmt, Rolldown and tsdown behind one command |

The bundled development mode closes a circle. Serving every module separately had made Vite fast, but [large applications make the browser process a large number of requests](https://vite.dev/blog/announcing-vite8-1). With a native bundler, bundling can be the faster choice again.

Bun reached a similar place from the runtime. It [added a bundler in May 2023](https://bun.com/blog/bun-bundler), and [Bun 1.5](https://bun.com/blog/bun-v1.5) also type-checks, lints, formats and compiles programs to native executables.

VoidZero first planned a [commercial licence for Vite+](https://voidzero.dev/posts/announcing-vite-plus), then [released it under MIT](https://voidzero.dev/posts/announcing-vite-plus-alpha), and [joined Cloudflare](https://voidzero.dev/posts/voidzero-cloudflare) in June 2026. The [linter history](../linting/history.md#javascript-oxc-voidzero-and-cloudflare) covers that move.

What became easier: one set of plugins and one engine from the first save to production. What remains hard: independence. Vercel funds Turbopack, ByteDance Rspack, Cloudflare Rolldown and Anthropic Bun, so choosing a bundler now also means choosing a sponsor.
