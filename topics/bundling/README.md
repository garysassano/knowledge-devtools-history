# JavaScript bundlers and build tools — tool selection

[All categories](../../README.md) · [History](history.md)

One row per tool, in ascending order of the earliest verified public milestone. The date links to its source; npm registry records give publication times for packages without a GitHub release. Generations are editorial and overlap; the [history](history.md#generations) explains them. Status was checked in December 2026.

| Date                                                                    | Tool        | Milestone                                                                                              | Generation                      | Choose when                                                                          |
| ----------------------------------------------------------------------- | ----------- | ------------------------------------------------------------------------------------------------------ | ------------------------------- | ------------------------------------------------------------------------------------ |
| [2011-02-03](https://registry.npmjs.org/browserify)                     | Browserify  | 0.0.1 on npm                                                                                           | G1 · Module bundlers            | Historical for new projects                                                          |
| [2012-03-11](https://registry.npmjs.org/webpack)                        | webpack     | 0.1.0 on npm; [5.0 on 2020-10-10](https://webpack.js.org/blog/2020-10-10-webpack-5-release/)           | G1 → G2 · Configurable bundlers | Keeping an application that depends on its plugins or on Module Federation           |
| [2015-05-14](https://registry.npmjs.org/rollup)                         | Rollup      | 0.1.0 on npm; [5.0.0 on 2026-12-17](https://github.com/rollup/rollup/releases/tag/v5.0.0)              | G2 · ES module bundlers         | Building a library with Rollup plugins that Rolldown does not run yet                |
| [2017-12-05](https://registry.npmjs.org/parcel-bundler)                 | Parcel      | 1.0.0 on npm; [2.0 on 2021-10-13](https://parceljs.org/blog/v2/)                                       | G2 · Zero configuration         | Building a site from HTML files without writing configuration                        |
| [2020-04-07](https://registry.npmjs.org/esbuild)                        | esbuild     | 0.0.11, first regular release on npm                                                                   | G3 · Native bundlers            | Bundling scripts, servers or Lambda functions fast, with few plugins                 |
| [2020-04-21](https://registry.npmjs.org/vite)                           | Vite        | 0.1.0 on npm; [2.0 on 2021-02-16](https://vite.dev/blog/announcing-vite2)                              | G3 → G4 · Unified toolchains    | Building a web application with almost any framework                                 |
| [2022-10-25](https://vercel.com/blog/turbopack)                         | Turbopack   | Alpha in Next.js 13; [default since Next.js 16](https://nextjs.org/blog/next-16)                       | G3 · Native bundlers            | Building with Next.js, where it is the default                                       |
| [2023-03-06](https://rspack.rs/blog/announcing-0-1)                     | Rspack      | 0.1 announced; [2.0 on 2026-04-22](https://rspack.rs/blog/announcing-2-0)                              | G3 · Native bundlers            | Speeding up a webpack build while keeping its configuration and most plugins         |
| [2023-05-16](https://bun.com/blog/bun-bundler)                          | Bun bundler | Beta                                                                                                   | G4 · Unified toolchains         | Building for the Bun runtime                                                         |
| [2024-03-09](https://registry.npmjs.org/tsdown)                         | tsdown      | 0.0.1 on npm                                                                                           | G4 · Unified toolchains         | Building a TypeScript library. It wraps Rolldown and replaces tsup                   |
| [2024-04-01](https://github.com/rolldown/rolldown/releases/tag/v0.10.0) | Rolldown    | 0.10.0, earliest GitHub release; [1.0 in May 2026](https://voidzero.dev/posts/announcing-rolldown-1-0) | G4 · Unified toolchains         | Needing a general bundler with Rollup’s plugin interface. Vite users already have it |
| [2026-09-28](https://voidzero.dev/posts/announcing-vite-plus-1-0)       | Vite+       | 1.0                                                                                                    | G4 · Unified toolchains         | Wanting one command and one configuration file for the whole frontend toolchain      |

## Notes for choosing

- Start from the framework. Next.js uses Turbopack and many others use Vite, so the bundler is usually already chosen.
- Applications and libraries need different tools. An application wants a development server and split output; a library wants clean modules and type declarations.
- tsup is [no longer actively maintained](https://github.com/egoist/tsup) and points its users to tsdown.
- A bundler removes types without checking them. Run a [type checker](../type-checking/README.md) as a separate step.
- You may not need one. Node.js [runs TypeScript files directly](https://nodejs.org/api/typescript.html) when they use only syntax that can be erased.
- Speed figures are vendor benchmarks. Measure on your own project.
