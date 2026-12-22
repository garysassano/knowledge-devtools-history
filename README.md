# Knowledge: Developer tools history

When did each developer tool ship, what did it change about how people work, and why did the next approach emerge? Each category has a table for choosing a tool and a history that explains the turning points.

| Category                         | Choose a tool                                                                                   | Read the story                                                                    |
| -------------------------------- | ----------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------- |
| Infrastructure as Code           | [Compare tools by date and generation](topics/iac/README.md)                                    | [From host policy to infrastructure libraries](topics/iac/history.md)             |
| Development Environments as Code | [Compare tools](topics/deac/README.md) · [Platform adoption](topics/deac/adoption.md)           | [Machines, workspaces and packages, from Vagrant to jdix](topics/deac/history.md) |
| CI/CD                            | [Compare tools](topics/cicd/README.md)                                                          | [From build servers to portable pipelines](topics/cicd/history.md)                |
| Policy as Code                   | [Compare tools](topics/pac/README.md)                                                           | [From XACML to Rego, Cedar and Dogwood](topics/pac/history.md)                    |
| Linters and formatters           | [Compare tools](topics/linting/README.md) · [By language](topics/linting/README.md#by-language) | [From lint to Ruff, Biome, Oxlint and arbitre](topics/linting/history.md)         |
| Web servers                      | [Compare tools](topics/web-servers/README.md)                                                   | [From CERN httpd to automatic HTTPS](topics/web-servers/history.md)               |

## Using this to choose a tool

Start with the category’s table and its notes, then read the turning point that produced the tool. These patterns recur across categories, so check each candidate for them:

- **The licence can change after you adopt it.** Terraform moved to the Business Source License in 2023 and [OpenTofu was forked from it](topics/iac/history.md#hashicorp-the-licence-change-and-opentofu). Ask who owns the code and whether a fork could keep your work running.
- **The owner can lose interest while the idea survives.** HashiCorp ended CDKTF and [a community continued it as CDK Terrain](topics/iac/history.md#how-cdktf-changed-hands); Rome’s company closed and [its maintainers continued as Biome](topics/linting/history.md#javascript-from-rome-to-biome). An open licence and active outside contributors made both possible.
- **Fast toolchains are often funded by one company.** [Astral](topics/linting/history.md#python-ruff-and-astral) and [VoidZero](topics/linting/history.md#javascript-oxc-voidzero-and-cloudflare) both found larger owners in 2026. Prefer tools whose configuration and output another tool can take over.
- **A project can split over names and decisions.** [nginx and Varnish](topics/web-servers/history.md#who-controls-the-project) both did. Follow the people who do the work as well as the name.
- **A quiet tool can fall behind its platform.** Workflow linters have to follow GitHub’s syntax, which is part of [how arbitre came about](topics/linting/history.md#scripts-and-workflows-get-linters). Look at recent releases, not only at popularity.
- **Layers are separate choices.** [Runners](topics/cicd/history.md#runners-are-a-separate-layer) change cost and speed without changing how a pipeline is written, so you can replace one layer at a time.

These patterns are this history’s interpretation; the linked pages hold the sources.

## Related

- [knowledge-cicd](https://github.com/garysassano/knowledge-cicd) covers how to build and cache in CI, with measurements and examples.
- [knowledge-aws](https://github.com/garysassano/knowledge-aws) compares AWS designs, such as cross-account events and monitoring.
- [news-archive](https://github.com/garysassano/news-archive) collects vendor announcements and release notes as they appear.

## Status

Every page cites official sources and was checked in December 2026. The [research plan](plan.md) records the scope, conventions and [remaining gaps](plan.md#remaining-gaps).
