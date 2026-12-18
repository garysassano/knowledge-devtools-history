# Which platforms adopted each workspace format?

[Compare tools](README.md) · [History](history.md)

Draft evidence by product generation. A dated example establishes use by that point. The first supported release can be earlier.

| Platform                 | Format            | Evidence                                                                                                                                         | Scope                                    |
| ------------------------ | ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------- |
| Eclipse Che              | Devfile 2.2.1     | [Versioned quickstart](https://devfile.io/docs/2.2.1/quickstart-che)                                                                             | Example workspace                        |
| OpenShift Dev Spaces 3.0 | Devfile v1 → v2   | [Release notes §2.3](https://docs.redhat.com/en/documentation/red_hat_openshift_dev_spaces/3.0/html/release_notes_and_known_issues/new-features) | Samples migrated to v2                   |
| Amazon CodeCatalyst      | Devfile           | [Dev Environment configuration](https://docs.aws.amazon.com/codecatalyst/latest/userguide/devenvironment-devfile.html)                           | Workspace configuration                  |
| VS Code                  | Remote Containers | [2019-05-02 preview](https://code.visualstudio.com/blogs/2019/05/02/remote-development)                                                          | Precursor to the open specification      |
| DevPod                   | Dev Containers    | [Project documentation](https://devpod.sh/)                                                                                                      | Reads devcontainer.json across providers |
| Gitpod Classic           | .gitpod.yml       | [Migration guide](https://ona.com/stories/migrating-from-classic-to-ona)                                                                         | Product-specific configuration           |
| Gitpod Flex → Ona        | Dev Containers    | [Flex history](https://ona.com/stories/naming-is-hard) · [Migration guide](https://ona.com/stories/migrating-from-classic-to-ona)                | devcontainer.json plus automations.yml   |

Next investigate GitHub Codespaces, JetBrains, Coder, IBM Wazi, odo and OpenShift. Record first support, default adoption, supported subset, migration path and retirement separately. Distinguish reading a format from generating it.
