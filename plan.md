# Research and implementation plan

## Goal

Write four histories that let a reader answer **when did a tool ship, what changed in the way people worked, and why did the next approach emerge?** Start with Jenkins and GoCD for CI/CD, Eclipse Che for the cloud workspace story, host configuration for IaC, and XACML for Policy as Code. Cover earlier roots where they explain the transition.

## Status

The first full research pass finished in December 2026. All four categories have a sourced selection table and history, and Development Environments as Code has its [platform adoption matrix](topics/deac/adoption.md).

| Category | Selection table                   | History                           | Done                                                                                                                                                                                                                   |
| -------- | --------------------------------- | --------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| IaC      | [18 tools](topics/iac/README.md)  | [History](topics/iac/history.md)  | Host configuration to infrastructure libraries; HashiCorp, BSL and OpenTofu; IBM; CDKTF sunset and CDK Terrain; Puppet to OpenVox; serverless and control planes                                                       |
| CI/CD    | [14 tools](topics/cicd/README.md) | [History](topics/cicd/history.md) | CruiseControl, Hudson and Jenkins; Cruise and GoCD; pipeline as code; reusable components including the GitLab CI/CD Catalog; Dagger; Earthly and runners as a separate layer                                          |
| DEaC     | [21 tools](topics/deac/README.md) | [History](topics/deac/history.md) | Machines, workspaces and packages; Codenvy, Che, Red Hat and IBM; Devfile v1 to v2; Codespaces and the open specification; Gitpod to Ona and OpenAI; Nix to mise-pkg                                                   |
| PaC      | [14 tools](topics/pac/README.md)  | [History](topics/pac/history.md)  | XACML; Sentinel and Cloud Custodian; Open Policy Agent, Rego and the move of its creators to Apple; Gatekeeper, Kyverno and ValidatingAdmissionPolicy; configuration scanners; Cedar, Verified Permissions and Dogwood |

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

Record dates as YYYY-MM-DD when supported, otherwise use the known month or year. Distinguish project start, first public build, preview, stable release, general availability, rename, open sourcing, fork and end of maintenance. Never substitute GitHub repository creation, commit time or a retrospective publication date for a release date. If evidence conflicts, retain both claims with event labels and explain the uncertainty.

For GitHub projects inspect the release notes, then the changelog at the tag. Check older hosting locations for migrated projects. Cite stable version URLs. Record only material changes after the initial release.

## Finish

Use the existing knowledge repositories as style references. Keep Markdown prose unwrapped. Use one formatter per file. The installed Vite+ command `vp fmt --check .` (Oxfmt) reported a missing workspace package in this Markdown-only checkout. Use `biome format .` here. Use Oxlint via `vp lint` if JavaScript or TypeScript is added. No package install is needed for these Markdown pages.

Check all relative links, inspect Mermaid rendering, verify each external source supports its specific event, and flag unresolved dates. Ensure each generation explains a tradeoff and each named core tool has a dated milestone or an explicit research gap. Keep operational workflow examples in knowledge-cicd.

## Remaining gaps

Close a gap by adding an official, dated source to the topic page.

- **IaC:** Google Cloud Deployment Manager launch and retirement; Infrastructure from Code products and agent-driven tools (no official, dated milestones verified yet); the exact Azure Resource Manager launch date in 2014; Puppet releases before “Beta Two” (2005-11-23).
- **CI/CD:** official first-release dates for CruiseControl, Travis CI and CircleCI (only years are verified); Hudson’s first release (official sources give 2004 only); Spinnaker, Concourse, Drone, Buildkite, Bitbucket Pipelines and AWS CodePipeline.
- **DEaC:** Codenvy’s founding and product launch; the CodeReady Workspaces 2.0 date; first-support dates for odo, IBM Wazi Developer and Firebase Studio’s `dev.nix`; Docker Compose’s first release before 0.3.0; DevPod’s maintenance status, as Loft Labs has not announced an end; Daytona and Microsoft Dev Box; when mise adopts mise-pkg.
- **Policy as Code:** AWS Config rules, Azure Policy and Google Cloud organization policies; relationship-based authorization (Zanzibar, OpenFGA, SpiceDB); Styra’s founding date and OPA’s first public announcement; whether Dogwood’s temporal policies can be analyzed like Cedar’s (reported by press, not stated in AWS documentation); Kyverno and Gatekeeper mutation milestones.
- **Access:** HashiCorp’s blog rate-limits automated reads (use the Wayback Machine), and CodeSandbox’s blog refuses them; their dates were confirmed through archived or syndicated official copies.

## Background essays

The handover’s four essays were read for discovery only and are not cited. Findings worth keeping:

- Adam Ruka (2023) proposes four IaC generations ending in “Infrastructure from Code”; this history keeps three plus parallel lineages until dated adoption evidence supports a fourth. His and Nordhero’s classifications of Ansible conflict (declarative versus imperative).
- Nordhero (2021) dates Terraform to June 2014; the 0.1.0 tag and HashiCorp’s announcement are dated 2014-07-28.
- Jonas Hecht (2021) dates GitLab’s `include` to 11.7 in early 2019; GitLab’s documentation records 10.5 Premium (February 2018) and the free tier in 11.4. CircleCI orbs (November 2018) predate his third wave.
- Saeed Zarinfam’s DEaC article refused automated access; his talk material groups Dev Containers, Devfile, Nix and Terraform as “DEaC standards”, which the history treats as layers.
