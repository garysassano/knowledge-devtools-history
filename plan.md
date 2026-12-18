# Research and implementation plan

## Goal

Write three histories that let a reader answer **when did a tool ship, what changed in the way people worked, and why did the next approach emerge?** Start with Jenkins and GoCD for CI/CD, Eclipse Che for the cloud workspace story, and host configuration for IaC. Cover earlier roots where they explain the transition.

The public repository already exists. The IaC examples are drafts pending review. Implement the remaining work in this checkout. No new repository or publishing service is needed.

## Deliverables

1. Give each category (`iac`, `deac`, `cicd`) two entry points. The topic README is the tool selection table. The companion `history.md` tells the story. Link both directly from the root index and link each page to its companion.
2. Review the [IaC selection draft](topics/iac/README.md) and [IaC story draft](topics/iac/history.md), then apply that pattern to CI/CD and DEaC.
3. Write a short `AGENTS.md` covering source standards, editing and validation. Keep this plan as a record of research leads and mark completed tasks.

## Tool selection · topics/{category}/README.md

Lead with one compact table in ascending release order. Use one row per tool and five columns. Link the date to its source.

| Date                                                                              | Tool        | Milestone                    | Generation     | Choose when                           |
| --------------------------------------------------------------------------------- | ----------- | ---------------------------- | -------------- | ------------------------------------- |
| [2026-02-18](https://github.com/open-constructs/cdk-terrain/releases/tag/v0.22.0) | CDK Terrain | First CDKTN release (0.22.0) | G3 · Libraries | Continuing an existing CDKTF codebase |

Prefer the earliest verified public release. Label a preview, announcement or GA precisely when it is the only evidence available. Keep unknown dates at the bottom. Show a transition such as G1 → G2 for tools that span generations. Use descriptive generation names so the table stands alone. Mark discontinued tools as historical and point to a successor where supported. Verify maintenance status and capabilities before recommending a tool for new projects.

## Story · topics/{category}/history.md

Organize the narrative around turning points. Follow one practical task through successive approaches. Explain what became easier, what remained difficult and why teams tried something else. Weave in the people and companies whose decisions changed the tools. Cover founding, acquisitions, licensing, stewardship and forks where they explain the outcome. Cite contemporary evidence for motives and distinguish interpretation from documented events.

For example, trace HashiCorp's decision to end CDKTF maintenance and the community's continuation as CDK Terrain. The selection table needs just two rows, both G3. The story explains why a change of steward mattered even though the programming model survived.

Keep secondary dates, diagrams, worked examples and competing interpretations here. For a company spanning multiple categories, give its full backstory one home and link to it from the other histories. The research tables below mix event types as working notes. Sort their evidence into the two pages during implementation.

Generations are editorial interpretations, can overlap and need no universal numbering. A tool can span generations. Avoid implying that later tools displaced earlier tools or that one inspired another based on dates alone.

## Research method

Prefer original release notes, tagged changelogs, project announcements, historical documentation and papers. Next use maintainer retrospectives. Use the four supplied essays to discover tools and compare interpretations. Attribute their taxonomies. The accessible DEaC preview exposed the outline only.

Record dates as YYYY-MM-DD when supported, otherwise use the known month or year. Distinguish project start, first public build, preview, stable release, general availability, rename, open sourcing, fork and end of maintenance. Never substitute GitHub repository creation, commit time or a retrospective publication date for a release date. If evidence conflicts, retain both claims with event labels and explain the uncertainty.

For GitHub projects inspect the release notes, then the changelog at the tag. Check older hosting locations for migrated projects. Cite stable version URLs. Record only material changes after the initial release. The milestones below are research already gathered, with gaps called out explicitly.

## CI/CD

Start with **Jenkins and GoCD** as two answers to different questions. Did this commit build? Can we follow this exact artifact through testing and promotion? Explain the CruiseControl background briefly.

| Date                      | Evidence and event                                                                                                                                                                                                                                                                               |
| ------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| 2004                      | [Hudson origins](https://community.jenkins.io/t/lets-thank-kohsuke-the-creator-of-jenkins/168)                                                                                                                                                                                                   |
| 2007 and 2010             | [Thoughtworks developed Cruise, then renamed it Go](https://www.gocd.org/2023/02/13/gocd-project-status/). GoCD came later. Verify the first commercial release separately.                                                                                                                      |
| 2011-01-29                | [Hudson community vote to adopt Jenkins](https://www.jenkins.io/blog/2011/01/29/jenkins/)                                                                                                                                                                                                        |
| 2011-02-02                | [Jenkins 1.396, first release under that name](https://www.jenkins.io/blog/2012/02/02/happy-birthday-jenkins/)                                                                                                                                                                                   |
| 2014-04-24                | [Go source available](https://www.gocd.org/2014/04/24/source-code-for-go-now-available/) following the [February announcement](https://www.gocd.org/2014/02/25/go-moving-to-open-source/)                                                                                                        |
| 2016-04-26                | [Jenkins 2.0 announcement](https://www.jenkins.io/blog/2016/04/26/jenkins-20-is-here/). Check earlier Workflow plugin releases before dating pipeline support.                                                                                                                                   |
| 2019-08-08 and 2019-11-13 | GitHub Actions [built-in CI/CD beta](https://github.blog/changelog/2019-08-08-updates-to-github-actions-limited-public-beta/) and [general availability](https://github.blog/changelog/2019-11-13-github-actions-is-generally-available/). Find the original 2018 automation preview separately. |
| 2022-03-30                | [Dagger public launch](https://dagger.io/blog/public-launch-announcement/). Date language SDKs separately.                                                                                                                                                                                       |

Test [Jonas Hecht’s three waves](https://medium.com/@jonashackt/stop-re-writing-pipelines-why-github-actions-drive-the-future-of-ci-cd-65b464b32b02) against actual releases. Follow server jobs and delivery pipelines into repository-defined pipelines (Travis CI, GitLab CI, Jenkinsfile), reusable components (CircleCI Orbs, GitHub Actions, GitLab components), then portable execution (Dagger, Earthly). Check each project's launch posts and archived docs. Look for reuse before Actions. Compare building once, testing and promoting the same artifact. Separate hosted runners from how pipelines are authored.

## Development Environments as Code

Lead with Eclipse Che for portable workspaces, then explain the older VM and package roots. Use [Saeed Zarinfam’s DEaC article](https://medium.com/cloudnativepub/from-iac-to-deac-development-environments-as-code-dfbcc7b065fb) to compare Dev Containers, Devfile, Nix and Terraform. They operate at different layers.

| Date                      | Evidence and event                                                                                                                                                                                                                                                                   |
| ------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| 2004                      | [Nix paper at LISA](https://www.usenix.org/legacy/publications/library/proceedings/lisa04/tech/full_papers/dolstra/dolstra_html/index.html). Find earliest public distribution in Nix archives.                                                                                      |
| 2010 and 2012-03-06       | [Vagrant development starts](https://www.hashicorp.com/en/blog/announcing-hashicorp) and [1.0.0 ships](https://github.com/hashicorp/vagrant/blob/v1.0.0/CHANGELOG.md). Check pre-1.0 tags.                                                                                           |
| 2016-03-03 and 2016-03-08 | [Eclipse Che 4.0 project release record](https://projects.eclipse.org/projects/ecd.che/releases/4.0.0) and [public announcement](https://www.eclipse.org/org/press-release/20160307_che.php). Reconcile release candidates with the final artifact.                                  |
| 2019-05-02                | [VS Code Remote Development preview](https://code.visualstudio.com/blogs/2019/05/02/remote-development). Date the open Dev Container specification separately.                                                                                                                       |
| 2022-08-29                | [Devbox introduction](https://www.jetify.com/blog/devbox). Explain how its package list creates an isolated shell through Nix.                                                                                                                                                       |
| 2023-05-16                | [DevPod launch](https://www.globenewswire.com/news-release/2023/05/16/2670245/0/en/Loft-Labs-Launches-New-Open-Source-Project-DevPod-For-Dev-Environments-As-Code-On-Any-Infrastructure.html/). [DevPod](https://devpod.sh/) uses devcontainer.json across infrastructure providers. |
| 2026-12-16                | [mise-pkg v0.0.1](https://github.com/jdx/mise-pkg/releases/tag/v0.0.1) reserved the name. [v0.0.2](https://github.com/jdx/mise-pkg/releases/tag/v0.0.2) introduced functional Rust libraries including Nix binary cache installation. Verify mise CLI integration independently.     |

Trace three overlapping paths. Research Vagrant to Docker and Compose for machine isolation, Codenvy and Che through Devfile, Gitpod, Codespaces, Coder and DevPod for workspace provisioning, and Nix, Devbox, mise and [mise-pkg](https://github.com/jdx/mise-pkg) for package delivery. Consult the Dev Container and Devfile specification histories, Eclipse release records and original project release notes. Compare onboarding a contributor who needs one compiler, a database and an editor. Identify which layers each tool supplies.

## Infrastructure as Code

Use the [selection table](topics/iac/README.md) and [history](topics/iac/history.md). Compare [Adam Ruka’s host and cloud generations](https://www.endoflineblog.com/history-and-future-of-infrastructure-as-code) with [Nordhero’s cloud and serverless waves](https://www.nordhero.com/posts/10-years-iac/).

- Fill the host configuration gap after CFEngine with Puppet, Chef, Ansible and Salt. Find launch announcements, early distribution archives and release tags.
- Trace CloudFormation and Terraform into Pulumi, AWS CDK and CDKTF. Recover previews and first stable dates separately. Explain synthesis versus deployment using a web service with a load balancer.
- Preserve the [CDKTF sunset](https://github.com/hashicorp/terraform-cdk#sunset-notice) on 2025-12-10 and [CDK Terrain 0.22.0](https://github.com/open-constructs/cdk-terrain/releases/tag/v0.22.0) on 2026-02-18. Show the community fork, package rename and compatibility. Separately trace Terraform to OpenTofu using its launch and stable release posts.
- Consider serverless frameworks, Crossplane and intent-driven tools as parallel approaches. Require evidence before claiming another generation.

## Finish

Use the existing knowledge repositories as style references. Keep Markdown prose unwrapped. Use one formatter per file. The installed Vite+ command `vp fmt --check .` (Oxfmt) reported a missing workspace package in this Markdown-only checkout. Use `biome format .` here. Use Oxlint via `vp lint` if JavaScript or TypeScript is added. No package install is needed for these Markdown drafts.

Check all relative links, inspect Mermaid rendering, verify each external source supports its specific event, and flag unresolved dates. Ensure each generation explains a tradeoff and each named core tool has a dated milestone or an explicit research gap. Keep operational workflow examples in knowledge-cicd.
