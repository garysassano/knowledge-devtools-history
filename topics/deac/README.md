# Development Environments as Code — tool selection

[All categories](../../README.md) · [History](history.md) · [Platform adoption](adoption.md)

Draft milestones. Package management and workspace provisioning evolved in parallel.

| Date                                                                                                                           | Tool              | Milestone                 | Generation                              | Choose when                                      |
| ------------------------------------------------------------------------------------------------------------------------------ | ----------------- | ------------------------- | --------------------------------------- | ------------------------------------------------ |
| [2004](https://www.usenix.org/legacy/publications/library/proceedings/lisa04/tech/full_papers/dolstra/dolstra_html/index.html) | Nix               | Research paper            | Package lineage                         | Defining reproducible package sets               |
| [2012-03-06](https://github.com/hashicorp/vagrant/blob/v1.0.0/CHANGELOG.md)                                                    | Vagrant           | 1.0                       | G1 · Machines                           | A project needs a complete VM                    |
| [2016-03-08](https://www.eclipse.org/org/press-release/20160307_che.php)                                                       | Eclipse Che       | Launch announcement       | G3 · Managed workspaces                 | Running shared development infrastructure        |
| [2020-05-06](https://github.blog/changelog/2020-05-06-github-codespaces-now-available-in-limited-public-beta/)                 | GitHub Codespaces | Limited public beta       | G3 · Managed → G4 · Portable workspaces | Hosting a repository’s Dev Container on GitHub   |
| [2022-08-29](https://www.jetify.com/blog/devbox)                                                                               | Devbox            | Introduction              | Package lineage                         | Declaring a Nix-backed shell with a package list |
| [2023-05-16](https://www.vcluster.com/blog/introducing-devpod-codespaces-but-open-source)                                      | DevPod            | Launch                    | G4 · Portable workspaces                | Using a Dev Container across providers           |
| [2026-12-16](https://github.com/jdx/mise-pkg/releases/tag/v0.0.2)                                                              | mise-pkg          | Functional Rust libraries | Package lineage                         | Embedding package installation in another tool   |

Still to date and classify — Docker and Compose (G2), Codenvy, Gitpod Classic, Flex, Ona, Coder and mise.
