# Agent handover

Continue implementing [knowledge-devtools-history](https://github.com/garysassano/knowledge-devtools-history) in `~/git/knowledge-devtools-history`. The repository is configured and pushed. The topic pages are drafts with starter research, primary sources and questions to resolve.

Read [AGENTS.md](AGENTS.md), [plan.md](plan.md), the [root index](README.md) and all existing topic files before editing. Reuse the research in those files. Work through all three categories and replace unfinished prompts with researched content.

## Objective

Build a historically accurate reference for humans and coding agents. Readers should be able to choose a tool quickly, then explore how generations of tools evolved, which innovations mattered and why teams changed their approach.

## Keep three perspectives separate

1. **Tool selection** belongs in each topic README. Keep a compact chronological table with release date, tool, release milestone, generation and use case. Make it readable independently of the narrative.
2. **Historical narrative** belongs in each topic’s history.md. Tell the stories of founders, companies, projects, acquisitions, forks, licensing changes, competing approaches and discontinued products. Explain what each generation solved and what limitations remained. Include sourced Mermaid genealogy diagrams and practical before-and-after comparisons.
3. **Standards adoption** belongs in [the DEaC adoption matrix](topics/deac/adoption.md). Track which platforms adopted each standard, when, why and to what extent. Document migrations from proprietary formats. Distinguish native implementations, partial support, integrations and generators.

## Infrastructure as Code

Review the [selection table](topics/iac/README.md) and [history](topics/iac/history.md). Research CFEngine, Puppet, Chef, Salt, Ansible, CloudFormation, Terraform, ARM Templates, Bicep, Pulumi, AWS CDK, CDKTF, CDK Terrain (CDKTN), OpenTofu, Crossplane and emerging approaches.

Cover HashiCorp’s history, IBM’s acquisition of HashiCorp, Terraform licensing changes, the OpenTofu fork, CDKTF discontinuation and the CDKTN community continuation. Explore the evolution from host configuration to declarative cloud provisioning, general-purpose programming languages and higher-level infrastructure abstractions.

## Development Environments as Code

Give this category particular attention. Expand the [selection table](topics/deac/README.md), [history](topics/deac/history.md) and [adoption matrix](topics/deac/adoption.md).

Research Vagrant, Nix, Docker, Docker Compose, Codenvy, Eclipse Che, Gitpod, Ona, GitHub Codespaces, DevPod, Devbox, devenv, Coder, JetBrains Space, CodeSandbox, mise and [mise-pkg](https://github.com/jdx/mise-pkg).

Follow these stories through the companies and design decisions involved.

- Codenvy, Eclipse Che, Red Hat and IBM, including the transition from CodeReady Workspaces to OpenShift Dev Spaces.
- Devfile origins, governance, adoption and migration from v1 to v2.
- Microsoft’s VS Code Remote Containers, GitHub Codespaces and the emergence of the open Dev Containers specification. Use Codespaces as the lead hosted example.
- Gitpod Classic’s proprietary `.gitpod.yml`, migration to Dev Containers through Flex, the Ona rebrand and OpenAI’s acquisition. Explain which automation remained platform-specific.
- Nix and the evolution of reproducible package-based development environments.

Research Devfile adoption by Eclipse Che, Red Hat OpenShift Dev Spaces, Amazon CodeCatalyst and JetBrains Space. Research Dev Containers adoption by GitHub Codespaces, VS Code, Visual Studio, JetBrains IntelliJ IDEA, CodeSandbox, DevPod and Gitpod/Ona.

Inspect the [official Dev Containers supporting tools list](https://github.com/devcontainers/spec/blob/main/docs/specs/supporting-tools.md) and its [Git history](https://github.com/devcontainers/spec/commits/main/docs/specs/supporting-tools.md) for additional products. Investigate other adopters of both standards. Distinguish actual adoption dates from documentation updates.

## CI/CD

Expand the [selection table](topics/cicd/README.md) and [history](topics/cicd/history.md). Open the main narrative with Jenkins and GoCD, including their Hudson and Cruise origins and the earlier CruiseControl background.

Research Bamboo, TeamCity, Travis CI, CircleCI, GitLab CI, Jenkins Pipeline, GitHub Actions, Dagger, Earthly and other historically significant tools. Explore centralized CI servers, delivery pipelines, pipeline as code, reusable pipeline components and portable programmable pipelines. Investigate company histories, acquisitions, pivots, shutdowns and architectural changes.

## Original inspiration

Read and build on these articles. Compare their interpretations with primary evidence. Identify any sections you could only access in preview.

- [History and future of Infrastructure as Code](https://www.endoflineblog.com/history-and-future-of-infrastructure-as-code)
- [10 years of cloud infrastructure as code](https://www.nordhero.com/posts/10-years-iac/)
- [From IaC to DEaC](https://medium.com/cloudnativepub/from-iac-to-deac-development-environments-as-code-dfbcc7b065fb)
- [Stop re-writing pipelines! Why GitHub Actions drive the future of CI/CD](https://medium.com/@jonashackt/stop-re-writing-pipelines-why-github-actions-drive-the-future-of-ci-cd-65b464b32b02)

## Research and delivery

- Conduct extensive online research. Prefer original announcements, GitHub releases, changelogs, historical documentation and founder accounts. Cite factual claims directly.
- Verify dates carefully. Distinguish project creation, previews, first public releases, general availability and renaming. Preserve uncertainty when evidence is incomplete.
- Treat generations as editorial interpretations. Allow overlapping generations and parallel lineages. Require evidence for influence and market leadership claims.
- Preserve discontinued products and add historically significant tools missing from the initial lists. Verify current availability before recommending tools.
- Keep Markdown concise, readable and extensible to future categories. Follow the repository’s formatting conventions.
- Work autonomously in this checkout. Validate formatting, links, diagrams, citations and internal consistency. Update the research plan as work is completed. Commit and push in logical increments. Report remaining gaps.
