# Development Environments as Code — who defines the workspace?

[All categories](../../README.md) · [Compare tools](README.md) · [Platform adoption](adoption.md)

Follow one contributor through the tools. They need a Go compiler, a PostgreSQL database and an editor configured for the project. For years a README listed the steps and each person followed them on their own machine. Development Environments as Code (DEaC) puts that setup in versioned files that a tool can execute. The tools differ in which part of the setup they own.

Gitpod’s [2019 launch post](https://web.archive.org/web/20190601000000/https://www.gitpod.io/blog/gitpod-launch/) named the idea directly: because the configuration “is versioned with the code”, it said, “We call this dev environment as code.”

## Three lineages

The lineages are editorial and overlap. A modern setup often uses one tool from each.

| Lineage    | What it defines                                     | Representative tools                                                                   | What remained hard                                                    |
| ---------- | --------------------------------------------------- | -------------------------------------------------------------------------------------- | --------------------------------------------------------------------- |
| Machines   | A virtual machine or container image and services   | Vagrant, Docker, Docker Compose                                                        | Editors and per-user setup stayed outside; heavy on laptops           |
| Workspaces | A container plus editor configuration and lifecycle | Eclipse Che and Devfile, VS Code Dev Containers, Codespaces, Gitpod/Ona, Coder, DevPod | Each host added its own extensions to the format; hosts came and went |
| Packages   | The exact tools and libraries in a shell            | Nix, Devbox, devenv, mise, jdix                                                        | Nix’s learning curve; services and editors need other tools           |

| Layer the contributor needs | Vagrant      | Docker + Compose  | Dev Container                  | Devfile                     | Nix / Devbox / devenv     | mise         |
| --------------------------- | ------------ | ----------------- | ------------------------------ | --------------------------- | ------------------------- | ------------ |
| Machine or VM               | Yes          | Local Docker host | From the host product          | From the Kubernetes cluster | No                        | No           |
| Base image                  | Box          | Image             | Image, Dockerfile or Compose   | Container components        | No                        | No           |
| Go compiler                 | Provisioner  | Image layer       | Image or Feature               | Image                       | Package                   | Tool version |
| PostgreSQL                  | Provisioner  | Compose service   | Compose service                | Second container component  | Package (devenv: service) | Usually not  |
| Editor settings             | No           | No                | `customizations` per editor    | Editor chosen by the host   | No                        | No           |
| Lifecycle commands          | Provisioners | Entrypoints       | `postCreateCommand` and others | Commands and events         | Shell hooks               | Tasks        |

```mermaid
flowchart LR
  Vagrant -->|"author founded"| HashiCorp
  Docker -->|"acquired Orchard, 2014"| Compose[Docker Compose]
  Fig -->|"renamed 2015"| Compose
  Codenvy -->|"open-sourced its kernel as"| Che[Eclipse Che]
  Codenvy -->|"acquired by, 2017"| RedHat[Red Hat]
  Che -->|"downstream"| CRW[CodeReady Workspaces]
  CRW -->|"renamed 2022"| DevSpaces[OpenShift Dev Spaces]
  Che -->|"introduced in Che 7"| Devfile
  RemoteContainers[VS Code Remote - Containers] -->|"format reused by"| Codespaces[GitHub Codespaces]
  Codespaces -->|"opened as"| Spec[Dev Containers specification]
  GitpodClassic[Gitpod Classic] -->|"replaced by"| Flex[Gitpod Flex]
  Flex -->|"renamed 2025"| Ona
  Ona -->|"acquired by, 2026"| OpenAI
  Nix -->|"engine for"| Devbox
  Nix -->|"engine for"| devenv
  Nix -->|"reimplemented in Rust by"| jdix
  misepkg[mise-pkg] -->|"renamed 2026"| jdix
  jdix -->|"engine for experimental nix: backend"| mise
  rtx -->|"renamed 2024"| mise
```

## Machines: Vagrant, Docker and Compose

Mitchell Hashimoto [published Vagrant 0.1.0 on 2010-03-08](https://rubygems.org/gems/vagrant/versions/0.1.0). A `Vagrantfile` in the repository described a virtual machine and how to provision it, so every contributor got the same operating system and packages regardless of their laptop. [Vagrant 1.0.0](https://github.com/hashicorp/vagrant/blob/v1.0.0/CHANGELOG.md) followed on 2012-03-06. Hashimoto [founded HashiCorp on 2012-11-27](https://web.archive.org/web/2024/https://www.hashicorp.com/blog/announcing-hashicorp) to develop Vagrant full time; the company’s later history, including Terraform, the licence change and IBM, lives in the [IaC history](../iac/history.md#hashicorp-the-licence-change-and-opentofu).

Solomon Hykes [first demonstrated Docker publicly at PyCon on 2013-03-15](https://www.docker.com/blog/docker-nine-years-young/). The project’s [changelog](https://github.com/moby/moby/blob/v1.0.0/CHANGELOG.md) begins with 0.1.1 on 2013-03-31 and reaches 1.0.0 on 2014-06-09. Containers made the environment an image that started in seconds rather than a VM that booted in minutes, and the same image could run in CI.

Orchard built Fig to start several containers from one file; [Fig 0.3.0](https://github.com/docker/compose/releases/tag/0.3.0) is its earliest GitHub release, on 2014-03-03. Docker [acquired Orchard on 2014-07-23](https://www.businesswire.com/news/home/20140723005443/en/Docker-Acquires-Orchard-to-Extend-Platform-Leadership), and the [1.1.0 release on 2015-02-25](https://github.com/docker/compose/releases/tag/1.1.0) renamed Fig to Docker Compose: `fig.yml` became `docker-compose.yml`. Docker [published the Compose Specification on 2020-04-07](https://www.docker.com/blog/announcing-the-compose-specification/) so other tools could implement the format.

What became easier: the contributor ran one command to get the database and the compiler. What remained hard: the editor, its extensions and the contributor’s own settings were still configured by hand, and running VMs or containers on a laptop was slow on some platforms.

## Workspaces: Codenvy, Eclipse Che, Red Hat and IBM

Codenvy built a hosted, browser-based workspace product. Red Hat later wrote that [Codenvy started Eclipse Che in 2014 by exporting and open-sourcing its cloud kernel](https://developers.redhat.com/blog/2017/05/25/why-redhat-is-acquiring-codenvy). The Eclipse Foundation [announced the initial release of Eclipse Che on 2016-03-08](https://www.eclipse.org/org/press-release/20160307_che.php), backed by Codenvy, Microsoft, Red Hat and SAP; the project’s [4.0 release record](https://projects.eclipse.org/projects/ecd.che/releases/4.0.0) is dated 2016-03-03. Che combined a workspace server, a cloud IDE and a plug-in platform: the workspace, not the laptop, became the unit a team shared.

Red Hat [announced it would acquire Codenvy on 2017-05-25](https://www.redhat.com/en/about/press-releases/red-hat-acquire-codenvy-provider-agile-and-cloud-native-development-tools), making Che central to its developer tooling. Red Hat made [CodeReady Workspaces, its supported Che distribution for OpenShift, generally available on 2019-02-05](https://www.redhat.com/en/about/press-releases/red-hat-introduces-industrys-first-kubernetes-native-integrated-developer-environment-red-hat-codeready-workspaces). [Eclipse Che 7 followed on 2019-09-17](https://developers.redhat.com/blog/2019/09/17/eclipse-che-kubernetes-native-ide-version-7-now-available), presented as a Kubernetes-native IDE and introducing the devfile as “developer environments as code”. IBM [closed its acquisition of Red Hat on 2019-07-09](https://uk.newsroom.ibm.com/2019-07-09-IBM-Closes-Landmark-Acquisition-of-Red-Hat-for-34-Billion-Defines-Open-Hybrid-Cloud-Future). IBM Z built on the same stack: [IBM Wazi Developer for Red Hat CodeReady Workspaces](https://ibm.github.io/zopeneditor-about/Blog/in-the-cloud-with-che.html) brought mainframe development to Che-based workspaces.

Three things changed hands separately. Ownership moved from Codenvy to Red Hat and, through Red Hat, to IBM. Governance of Che stayed with the Eclipse Foundation. The devfile specification moved again: Devfile was [accepted into the CNCF sandbox on 2022-01-11](https://www.cncf.io/projects/devfile/), and its site lists Amazon Web Services, IBM, JetBrains and Red Hat as contributors.

The architecture changed too. After a preview in Che 7.28, [Eclipse Che 7.42](https://github.com/eclipse-che/che/releases/tag/7.42.0) (2022-01-27) replaced the Java che-server with the [DevWorkspace Operator, a Kubernetes controller](https://newsroom.eclipse.org/eclipse-newsletter/2022/may/eclipse-che-gets-new-dev-environments-engine), and supported Devfile v2. Red Hat followed: on 2022-06-14 [CodeReady Workspaces became Red Hat OpenShift Dev Spaces 3.0](https://developers.redhat.com/articles/2022/04/01/codeready-workspaces-scales-now-red-hat-openshift-dev-spaces), built on the same operator, with code samples [migrated to Devfile v2](https://docs.redhat.com/en/documentation/red_hat_openshift_dev_spaces/3.0/html/release_notes_and_known_issues/new-features).

## Devfile v1 to v2

| Date       | Event                                                                                                                                                                                                                   |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 2019-09-17 | [Che 7](https://developers.redhat.com/blog/2019/09/17/eclipse-che-kubernetes-native-ide-version-7-now-available) introduces the devfile (`apiVersion: 1.0.0`)                                                           |
| 2021-01-18 | [Devfile 2.0.0](https://github.com/devfile/api/releases/tag/v2.0.0) released by the independent devfile/api project                                                                                                     |
| 2022-01-11 | [Devfile accepted into the CNCF sandbox](https://www.cncf.io/projects/devfile/)                                                                                                                                         |
| 2022-01-27 | [Che 7.42](https://newsroom.eclipse.org/eclipse-newsletter/2022/may/eclipse-che-gets-new-dev-environments-engine) makes the DevWorkspace engine and Devfile v2 available; “Version 1 Devfiles continue to be supported” |
| 2022-06-14 | [OpenShift Dev Spaces 3.0](https://docs.redhat.com/en/documentation/red_hat_openshift_dev_spaces/3.0/html/release_notes_and_known_issues/new-features) samples move to v2                                               |
| 2022-10-17 | [Devfile 2.2.0](https://github.com/devfile/api/releases/tag/v2.2.0)                                                                                                                                                     |
| 2024-04-26 | [Che 7.85.0](https://github.com/eclipse-che/che/releases/tag/7.85.0): “devfile v1 is deprecated and is not supported anymore”                                                                                           |
| 2024       | [Dev Spaces 3.14](https://docs.redhat.com/en/documentation/red_hat_openshift_dev_spaces/3.14/html/release_notes_and_known_issues/removed-functionalities) ends v1 support                                               |
| 2024-06-03 | [Devfile 2.3.0](https://github.com/devfile/api/releases/tag/v2.3.0)                                                                                                                                                     |

The [migration guide](https://devfile.io/docs/2.2.1/migrating-to-devfile-v2) lists the changes. `apiVersion` became `schemaVersion`. Components became a polymorphic type (`container`, `kubernetes`, `openshift`, `volume`, later `image`), the `dockerimage` type was renamed `container`, and `alias` became `name`. Commands gained groups (build, run, test, debug), `apply` and composite commands, and `workdir` became `workingDir`. Parents allowed one devfile to extend another, and events bound commands to lifecycle phases. Che’s editor and plug-ins left the devfile: since Che 7.42 they live in separate files such as `.che/che-editor.yaml`.

The same workspace, before and after:

```yaml
# Devfile v1 (Che 7): editor plug-in and containers in one file
apiVersion: 1.0.0
metadata:
  name: web-service
components:
  - type: chePlugin
    id: golang/go/latest
  - type: dockerimage
    alias: go
    image: quay.io/devfile/golang:latest
    mountSources: true
  - type: dockerimage
    alias: db
    image: postgres:16
    env:
      - name: POSTGRES_PASSWORD
        value: dev
commands:
  - name: run
    actions:
      - type: exec
        component: go
        command: go run .
        workdir: ${CHE_PROJECTS_ROOT}/web-service
```

```yaml
# Devfile v2: editor-neutral; Che reads the editor from .che/che-editor.yaml
schemaVersion: 2.2.0
metadata:
  name: web-service
components:
  - name: go
    container:
      image: quay.io/devfile/golang:latest
      mountSources: true
  - name: db
    container:
      image: postgres:16
      env:
        - name: POSTGRES_PASSWORD
          value: dev
commands:
  - id: run
    exec:
      component: go
      commandLine: go run .
      workingDir: ${PROJECT_SOURCE}
      group:
        kind: run
        isDefault: true
```

The schema change was mechanical and a converter existed, but compatibility ended where v1 had embedded Che-specific plug-ins: those had to move to editor configuration. Che kept v1 workspaces running for more than two years after v2 became the default, then removed them.

## Devfile beyond Eclipse Che

Three hosted or self-hosted services outside the Che family adopted Devfile v2, each with a subset:

- **JetBrains Space.** Space Dev Environments [added Devfile configuration on 2022-05-04](https://blog.jetbrains.com/space/2022/05/04/space-dev-environments-support-for-rider-devfile-configuration-and-more/), reading one `devfile.yaml` or several `*.devfile.yaml` files under `.space`. JetBrains [stopped selling Space in May 2024 and discontinued it on 2025-06-01](https://blog.jetbrains.com/space/2024/05/27/the-future-of-space/). Space’s Devfile support is separate from IntelliJ IDEA’s [Dev Containers integration](https://blog.jetbrains.com/idea/2023/06/intellij-idea-2023-2-eap-6/), which arrived in the 2023.2 cycle and continues.
- **Amazon CodeCatalyst.** AWS [previewed CodeCatalyst on 2022-12-01](https://aws.amazon.com/blogs/aws/announcing-amazon-codecatalyst-preview-a-unified-software-development-service/) and [made it generally available on 2023-04-20](https://aws.amazon.com/about-aws/whats-new/2023/04/general-availability-amazon-codecatalyst). Its Dev Environments [support Devfile 2.0.0](https://docs.aws.amazon.com/codecatalyst/latest/userguide/devenvironment-devfile.html) with `container` components, `exec` commands and `postStart` events, and apply a default universal devfile when a repository has none. AWS [closed CodeCatalyst to new customers on 2025-11-07](https://aws.amazon.com/codecatalyst/).
- **GitLab Workspaces.** Workspaces became [generally available in GitLab 16.7](https://archives.docs.gitlab.com/16.7/ee/user/workspace) on 2023-12-21 after a 16.0 beta. The [current rules](https://docs.gitlab.com/user/workspace/) require `schemaVersion: 2.2.0`, allow only `container` and `volume` components, and do not support `mountSources`, parents or projects.

Could a team reuse one file across them? Not unchanged. CodeCatalyst reads 2.0.0 and its example relies on `mountSources`; GitLab requires 2.2.0 and rejects `mountSources`. A minimal devfile with one container and `exec` commands ports with small edits, but each service’s editor integration and defaults stay its own.

## From Microsoft VS Code to GitHub Codespaces and an open specification

Microsoft [previewed Remote Development for VS Code on 2019-05-02](https://code.visualstudio.com/blogs/2019/05/02/remote-development), initially in Insiders builds. The Remote - Containers extension opened a folder inside a container described by `.devcontainer/devcontainer.json`, including which editor extensions to install there. Four days later Microsoft [announced a private preview of cloud-hosted development environments](https://devblogs.microsoft.com/visualstudio/intelligent-productivity-and-collaboration-from-anywhere/), which became Visual Studio Codespaces.

[GitHub Codespaces entered limited public beta on 2020-05-06](https://blog.github.com/changelog/2020-05-06-github-codespaces-now-available-in-limited-public-beta/), moving provisioning to GitHub. Microsoft then [consolidated Visual Studio Codespaces into GitHub Codespaces](https://devblogs.microsoft.com/visualstudio/visual-studio-codespaces-is-consolidating-into-github-codespaces/), announced on 2020-09-04, retiring the Azure offering in February 2021. Codespaces became [generally available for Team and Enterprise on 2021-08-11](https://blog.github.com/changelog/2021-08-11-codespaces-is-generally-available-for-team-and-enterprise/). The same day, [GitHub described moving its own engineering to Codespaces](https://blog.github.com/engineering/infrastructure/githubs-engineering-team-moved-codespaces/): bootstrapping a codespace for the 13 GB github/github repository initially took upwards of 45 minutes, and the team brought it to about five. Free usage for personal accounts [rolled out on 2022-11-09](https://blog.github.com/changelog/2022-11-09-codespaces-for-free-and-pro-accounts/).

The hosted service preceded the open specification. The containers.dev site [went up on 2022-04-08](https://github.com/devcontainers/devcontainers.github.io/commit/babc3483f0a89b6125ef9681fc4db8fc2f7267ac), and on 2022-05-18 [Microsoft and GitHub released an open-source CLI as part of the new Development Containers Specification](https://code.visualstudio.com/blogs/2022/05/18/dev-container-cli), a reference implementation other tools could embed. In September 2022 the extension’s name changed from Remote - Containers to Dev Containers ([site rename](https://github.com/devcontainers/devcontainers.github.io/commit/af0014aca6d88478d4db27d41f8e4d0e651c526d)). Products then implemented the format with their own extensions: Codespaces, for example, [ignores bind mounts except the Docker socket and reads `customizations.codespaces`](https://containers.dev/supporting#github-codespaces).

```jsonc
// .devcontainer/devcontainer.json for the contributor’s web service
{
  "name": "web-service",
  "dockerComposeFile": "compose.yaml",
  "service": "app",
  "workspaceFolder": "/workspace",
  "features": { "ghcr.io/devcontainers/features/go:1": {} },
  "forwardPorts": [8080],
  "postCreateCommand": "go mod download",
  "customizations": { "vscode": { "extensions": ["golang.go"] } }
}
```

The [adoption matrix](adoption.md#dev-containers) tracks which products read this file and when they joined the official list.

## Gitpod Classic, Flex and Ona

Gitpod came from TypeFox, the Kiel team behind the Eclipse Theia IDE. Its [public launch on 2019-04-05](https://web.archive.org/web/20190601000000/https://www.gitpod.io/blog/gitpod-launch/), which ended a beta, described `.gitpod.yml`, versioned with the code, as “dev environment as code”: it named a Docker image, startup tasks, ports and editor layout, and drove prebuilds. Gitpod [open-sourced the platform on 2020-08-25](https://www.globenewswire.com/news-release/2020/08/25/2083283/0/en/gitpod-fundamentally-changes-development-workflows-with-the-industry-s-first-open-source-solution-for-automated-pre-built-dev-environments.html) and offered a self-hosted edition.

```yaml
# .gitpod.yml (Gitpod Classic)
image: gitpod/workspace-postgres
tasks:
  - init: go mod download
    command: go run .
ports:
  - port: 8080
vscode:
  extensions:
    - golang.go
```

[Gitpod Flex launched in October 2024](https://ona.com/stories/naming-is-hard) on a new architecture, initially for Free and Flex plans; by 2025-04-30 it was generally available for Enterprise too and dropped the “Flex” name. [Gitpod became Ona on 2025-09-02](https://ona.com/stories/gitpod-is-now-ona), repositioned as an AI software engineer. The [Classic migration guide](https://ona.com/stories/migrating-from-classic-to-ona) set the Classic sunset for 2025-10-15. Its `gitpod env migrate` command split `.gitpod.yml` into `.devcontainer/devcontainer.json`, for the image, editor extensions and ports, and `.gitpod/automations.yml`, for tasks and services. Prebuilds gave way to a Dev Container build cache.

```yaml
# Automations after migration; current Ona docs name the file .ona/config.yaml
services:
  database:
    name: PostgreSQL
    commands:
      start: docker compose up postgres
      ready: docker compose exec postgres pg_isready
    triggeredBy:
      - postDevcontainerStart
tasks:
  run:
    name: Run the service
    command: go run .
    triggeredBy:
      - postDevcontainerStart
```

The Dev Container half could move to Codespaces, DevPod or Coder. The automations half, along with prebuild behaviour, stayed Ona-specific, as the [automations documentation](https://ona.com/docs/ona/configuration/tasks-and-services/overview) shows.

[OpenAI announced on 2026-06-11 that it would acquire Ona](https://openai.com/index/openai-to-acquire-ona/) for its Codex ecosystem, and [Ona confirmed the close on 2026-08-10](https://ona.com/stories/ona-joins-openai). On 2026-10-13 Ona [announced that Ona Cloud would shut down on 2026-10-31](https://ona.com/stories/ona-core-shutdown), with new signups closed and users directed to Codex Cloud. The hosted service ended; the repositories’ `devcontainer.json` files did not depend on it.

## Self-hosted and provider-neutral workspaces

**Coder.** Coder’s open-source platform [first released on 2022-03-29](https://github.com/coder/coder/releases/tag/v0.3.0) and reached [2.0.0 on 2023-08-03](https://github.com/coder/coder/releases/tag/v2.0.0). Workspaces are defined by Terraform templates, so the same tool that provisions infrastructure provisions the developer’s machine. Coder first supported Dev Containers through [Envbuilder](https://coder.com/docs/admin/integrations/devcontainers/envbuilder), which builds a workspace image from `devcontainer.json` without Docker. Coder [made its built-in Dev Containers integration, based on the reference CLI, generally available in v2.24.0 on 2025-07-01](https://github.com/coder/coder/releases/tag/v2.24.0); its docs now describe Envbuilder as in maintenance mode.

**DevPod.** Loft Labs [launched DevPod on 2023-05-16](https://www.vcluster.com/blog/introducing-devpod-codespaces-but-open-source) as an open-source client that runs a `devcontainer.json` on a local Docker host, a remote machine or a cloud through pluggable providers. Its last stable release was [v0.6.15 on 2025-03-10](https://github.com/loft-sh/devpod/releases/tag/v0.6.15), followed by prereleases until 2025-06-23. The repository is not archived, but new releases have stalled.

**Daytona.** Daytona’s [0.1.0 alpha on 2024-03-06](https://github.com/daytonaio/daytona/releases/tag/v0.1.0) was an open-source environment manager that [read Dev Containers first](https://github.com/daytonaio/daytona/tree/v0.1.0#readme) and planned to add Devfile and Nix. The repository now states that [core development moved to a private codebase in June 2026](https://github.com/daytonaio/daytona#readme); it stays public but receives no more fixes.

**Microsoft Dev Box.** Microsoft made [Dev Box generally available on 2023-07-10](https://azure.microsoft.com/en-us/blog/dev-optimized-cloud-based-workstations-microsoft-dev-box-is-now-generally-available/). It hosted whole Windows workstations rather than containers, for work that a Linux container cannot hold. Microsoft [retires it on 2028-09-18](https://learn.microsoft.com/en-us/azure/dev-box/dev-box-retirement-guide) and recommends Windows 365.

**CodeSandbox.** CodeSandbox [added Dev Container support in October 2023](https://codesandbox.io/blog/introducing-dev-container-support-in-codesandbox), and [Together AI acquired the company on 2024-12-12](https://www.together.ai/blog/codesandbox-acquisition-together-code-interpreter).

## Packages: Nix, Devbox, devenv, mise and jdix

Eelco Dolstra, Merijn de Jonge and Eelco Visser presented [Nix at LISA 2004](https://www.usenix.org/legacy/publications/library/proceedings/lisa04/tech/full_papers/dolstra/dolstra_html/index.html), and [Nix 0.6 is dated 2004-11-14](https://nix.dev/manual/nix/2.24/release-notes/rl-0.6). Nix builds each package in isolation into a store path derived from all its inputs, so two projects can use different versions of the same library side by side and a shell can be reproduced exactly. [Nix 2.4 (2021-11-01)](https://nix.dev/manual/nix/2.24/release-notes/rl-2.4) introduced flakes, still marked experimental, to pin a project’s inputs in a lock file. Hosted platforms adopted Nix as their environment format: Replit [moved to Nix on 2021-05-24](https://replit.com/blog/nix) to offer over 30,000 OS packages, and Google’s Firebase Studio reads a `.idx/dev.nix` file, ahead of its [announced shutdown on 2027-03-22](https://firebase.google.com/docs/studio/migrating-project).

Nix’s language kept many teams away, so newer tools wrapped it:

- **Devbox.** Jetpack.io (later Jetify) [introduced Devbox on 2022-08-29](https://www.jetify.com/blog/devbox): list packages in `devbox.json` and Devbox uses Nix to create an isolated shell. Its [README](https://github.com/jetify-com/devbox) describes the packages as operating-system level, drawn from Nixpkgs, and offers to generate a devcontainer or Dockerfile from the same definition.
- **devenv.** Cachix released [devenv 0.1 on 2022-11-11](https://github.com/cachix/devenv/releases/tag/v0.1) and [1.0, rewritten in Rust, in March 2024](https://devenv.sh/blog/2024/03/20/devenv-10-rewrite-in-rust/). It exposes Nix modules for languages, services and processes.

mise came from the asdf tradition rather than Nix. The developer jdx published rtx, [first released to crates.io on 2023-01-15](https://crates.io/crates/rtx-cli), and [renamed it mise in v2024.1.0 on 2024-01-02](https://github.com/jdx/mise/releases/tag/v2024.1.0). mise pins per-project tool versions in `mise.toml`, installing mostly prebuilt binaries through [backends](https://mise.jdx.dev/dev-tools/backends/) such as aqua, GitHub releases, cargo and npm, and also manages environment variables and tasks.

```jsonc
// devbox.json: Nixpkgs packages, including the database
{
  "packages": ["go@1.23", "postgresql@16"],
  "shell": { "init_hook": ["go mod download"] }
}
```

```toml
# mise.toml: developer tools; the database usually comes from Compose or the host
[tools]
go = "1.23"
```

### jdix: Nix without installing Nix

Devbox and devenv made Nix easier to write, but both still run Nix, and a normal Nix installation needs root access, a `/nix` directory and usually a daemon. That is a lot to ask of a tool that only wants to install one more backend’s packages. jdx’s answer was a separate implementation, and it changed scope quickly.

| Date       | Event                                                                                                                                                                                                                                                                                                          |
| ---------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 2026-12-16 | [mise-pkg 0.0.2](https://github.com/jdx/jdix/releases/tag/v0.0.2), the first functional release after a [name placeholder](https://github.com/jdx/jdix/releases/tag/v0.0.1): Rust libraries that verify a pinned Nix binary-cache closure and install it into a private prefix, plus Homebrew and Conda groups |
| 2026-12-19 | [mise-pkg 0.0.3](https://github.com/jdx/jdix/releases/tag/v0.0.3) evaluates and builds flakes natively. By then the repository [has become jdx/jdix](https://github.com/jdx/jdix/pull/509)                                                                                                                     |
| 2026-12-20 | [0.0.4](https://github.com/jdx/jdix/releases/tag/v0.0.4) renames the crates from `mise-pkg-*` to `jdix-*` and adds the `jdix` command, with a strict Nix 2.36 compatibility mode                                                                                                                               |
| 2026-12-20 | [1.0.0](https://github.com/jdx/jdix/releases/tag/v1.0.0) adds configuration files, completions and remote flakes; [1.1.0](https://github.com/jdx/jdix/releases/tag/v1.1.0) adds automatic garbage collection                                                                                                   |
| 2026-12-21 | [mise 2026.12.15](https://github.com/jdx/mise/releases/tag/v2026.12.15) ships experimental Nix support built on jdix                                                                                                                                                                                           |

[jdix](https://github.com/jdx/jdix) describes itself as an MIT-licensed reimplementation of Nix in Rust: evaluator, store and builder. It keeps packages in a private store under the user’s home directory and rewrites the store paths inside them, so it needs neither root nor `/nix`. The project gives [two reasons for not wrapping Nix](https://jdix.jdx.dev/faq): users of mise should not have to install a system daemon, and an MIT-licensed Rust library is easier to embed than LGPL C++. The same page says the name combines jdx’s handle with the “-ix” of Nix and Lix. A few on-disk names and the maintainers’ internal `mise-pkg` command keep the old name.

The two package lines now meet in one file:

```toml
# mise.toml: a prebuilt tool and a Nix package, no Nix installation
[settings]
experimental = true

[tools]
go = "1.23"
"nix:jq" = "1.8.2"
```

A repository that already has a `flake.nix` can be entered with `mise nix dev` or `jdix dev`, without a `mise.toml`.

What became easier: a contributor can use a project’s flake, or a single Nixpkgs package, without changing the machine first. What remains uncertain or hard: jdix reached 1.0 four days after its first functional release, and mise labels its integration experimental. The project tests compatibility against [106 frozen flakes](https://github.com/jdx/jdix/blob/main/crates/jdix-nix-build/tests/real-flakes/README.md), which is its own evidence rather than an independent review. Local builds on Linux need Bubblewrap and user namespaces, Windows works only through WSL2, and [NixOS configuration is out of scope](https://jdix.jdx.dev/why-jdix).
