# Which platforms adopted each workspace format?

[Compare tools](README.md) · [History](history.md)

[GitHub Codespaces](https://docs.github.com/en/codespaces/setting-up-your-project-for-codespaces/introduction-to-dev-containers) is the starting point for the hosted Dev Containers story. See [how Microsoft and GitHub developed the format](history.md#from-microsoft-vs-code-to-github-codespaces-and-an-open-specification) before comparing other implementations.

Draft evidence by product generation. A dated example establishes use by that point. The first supported release can be earlier.

| Platform                         | Format            | Evidence                                                                                                                                         | Scope                                                         |
| -------------------------------- | ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------- |
| Eclipse Che                      | Devfile 2.2.1     | [Versioned quickstart](https://devfile.io/docs/2.2.1/quickstart-che)                                                                             | Example workspace                                             |
| OpenShift Dev Spaces 3.0         | Devfile v1 → v2   | [Release notes §2.3](https://docs.redhat.com/en/documentation/red_hat_openshift_dev_spaces/3.0/html/release_notes_and_known_issues/new-features) | Samples migrated to v2                                        |
| Amazon CodeCatalyst              | Devfile 2.0.0     | [Dev Environment configuration](https://docs.aws.amazon.com/codecatalyst/latest/userguide/devenvironment-devfile.html)                           | Workspace configuration                                       |
| JetBrains Space Dev Environments | Devfile           | [2022-05-04 announcement](https://blog.jetbrains.com/space/2022/05/04/space-dev-environments-support-for-rider-devfile-configuration-and-more/)  | One devfile.yaml or several *.devfile.yaml files under .space |
| GitHub Codespaces                | Dev Containers    | [Spec project](https://github.com/devcontainers/spec/blob/main/docs/specs/supporting-tools.md#github-codespaces)                                 | Hosted environments with Codespaces-specific customizations   |
| CodeSandbox                      | Dev Containers    | [Spec project](https://github.com/devcontainers/spec/blob/main/docs/specs/supporting-tools.md#codesandbox)                                       | Cloud workspaces on microVMs, with per-branch environments    |
| VS Code                          | Remote Containers | [2019-05-02 preview](https://code.visualstudio.com/blogs/2019/05/02/remote-development)                                                          | Precursor to the open specification                           |
| DevPod                           | Dev Containers    | [Project documentation](https://devpod.sh/)                                                                                                      | Reads devcontainer.json across providers                      |
| Gitpod Classic                   | .gitpod.yml       | [Migration guide](https://ona.com/stories/migrating-from-classic-to-ona)                                                                         | Product-specific configuration                                |
| Gitpod Flex → Ona                | Dev Containers    | [Flex history](https://ona.com/stories/naming-is-hard) · [Migration guide](https://ona.com/stories/migrating-from-classic-to-ona)                | devcontainer.json plus automations.yml                        |

## Editors, command-line tools and generators

The Dev Containers project maintains [Supporting Tools and Services](https://github.com/devcontainers/spec/blob/main/docs/specs/supporting-tools.md) and a [rendered version](https://containers.dev/supporting). Its [revision history](https://github.com/devcontainers/spec/commits/main/docs/specs/supporting-tools.md) can establish when a product appeared on the list. Verify its actual launch date separately.

| Product                 | Integration                                            | Evidence                                                                                                     |
| ----------------------- | ------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------ |
| Visual Studio 2022 17.4 | C++ projects with CMake Presets                        | [Microsoft](https://devblogs.microsoft.com/cppblog/dev-containers-for-c-in-visual-studio/)                   |
| IntelliJ IDEA           | Local Docker or remote SSH environments                | [JetBrains](https://www.jetbrains.com/help/idea/connect-to-devcontainer.html)                                |
| Emacs                   | Community extension                                    | [devcontainer.el](https://johannes-mueller.github.io/devcontainer.el/)                                       |
| Dev Container CLI       | Reference implementation                               | [Project](https://github.com/devcontainers/cli)                                                              |
| VS Code                 | Dev Containers extension and its CLI                   | [Extension CLI](https://code.visualstudio.com/docs/remote/devcontainer-cli)                                  |
| Cachix devenv           | Generates a Dev Container configuration                | [Spec project](https://github.com/devcontainers/spec/blob/main/docs/specs/supporting-tools.md#cachix-devenv) |
| Jetify Devbox           | Generates a configuration for a Nix-backed environment | [Devbox](https://www.jetify.com/docs/devbox)                                                                 |

Next investigate Coder, IBM Wazi, odo and OpenShift. Record first support, default adoption, supported subset, migration path and retirement separately.
