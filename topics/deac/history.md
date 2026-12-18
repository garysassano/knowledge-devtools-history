# Who defines the development workspace?

[Compare tools](README.md) · [Platform adoption](adoption.md)

## Codenvy, Eclipse Che, Red Hat and IBM

[Red Hat traces Che to Codenvy’s open sourcing work in 2014](https://developers.redhat.com/blog/2017/05/25/why-redhat-is-acquiring-codenvy). Eclipse [announced Che in 2016](https://www.eclipse.org/org/press-release/20160307_che.php). Red Hat announced its intent to acquire Codenvy in 2017, and [IBM closed its Red Hat acquisition in July 2019](https://uk.newsroom.ibm.com/2019-07-09-IBM-Closes-Landmark-Acquisition-of-Red-Hat-for-34-Billion-Defines-Open-Hybrid-Cloud-Future).

Trace Che through CodeReady Workspaces and OpenShift Dev Spaces. Separate company ownership, Eclipse governance and contributions to the specification. Investigate [IBM Z’s use of Che](https://ibm.github.io/zopeneditor-about/Blog/in-the-cloud-with-che.html).

## Devfile v1 to v2

Reconstruct the timeline from [schema releases](https://github.com/devfile/api/releases), Che releases and downstream migrations. Show one workspace before and after the change. Explain which components, commands and editor settings moved, what converted automatically and where compatibility ended. Use the [adoption matrix](adoption.md) to compare implementations.

## Devfile beyond Eclipse Che

Compare [JetBrains Space](https://blog.jetbrains.com/space/2022/05/04/space-dev-environments-support-for-rider-devfile-configuration-and-more/) and [Amazon CodeCatalyst](https://docs.aws.amazon.com/codecatalyst/latest/userguide/devenvironment-devfile.html). Could a team reuse the same file across both services? Check file discovery, supported components and commands. Distinguish Space’s Devfile support from IntelliJ IDEA’s Dev Container integration.

## Gitpod Classic, Flex and Ona

[Gitpod Flex launched in October 2024](https://ona.com/stories/naming-is-hard) with a Dev Container approach. [Gitpod became Ona on September 2, 2025](https://ona.com/stories/gitpod-is-now-ona). The [Classic migration guide](https://ona.com/stories/migrating-from-classic-to-ona) splits the old configuration between environment definition and automation. Show a small migration and identify which pieces a developer could carry to another platform.

[OpenAI announced the acquisition on June 11, 2026](https://openai.com/index/openai-to-acquire-ona/). [Ona confirmed closing on August 10](https://ona.com/stories/ona-joins-openai). Follow the [Ona Cloud shutdown notice](https://ona.com/stories/ona-core-shutdown) and distinguish hosted service availability from the fate of the format.

## Parallel histories

Trace VM provisioning through containers and managed workspaces. Compare that path with Nix, Devbox and mise-pkg by following a contributor who needs a compiler, database and editor.
