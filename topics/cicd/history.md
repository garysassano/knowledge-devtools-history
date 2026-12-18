# From build jobs to portable pipelines

[Compare tools](README.md) · [Research notes](../../plan.md#cicd)

## Jenkins and GoCD

Jenkins grew out of [Hudson](https://www.jenkins.io/blog/2011/01/29/jenkins/). [Thoughtworks traces GoCD to Cruise in 2007](https://www.gocd.org/2023/02/13/gocd-project-status/), renamed Go in 2010. Compare answering “Did the build pass?” with “Which build reached production?”

## Pipelines enter version control

Trace the shift from server configuration to project files through Travis CI, GitLab CI and the Jenkins Workflow plugin. Explain what changed with Jenkins 2.0.

## Pipelines become reusable

Compare CircleCI Orbs, GitHub Actions and GitLab components. Test [Jonas Hecht’s three waves](https://medium.com/@jonashackt/stop-re-writing-pipelines-why-github-actions-drive-the-future-of-ci-cd-65b464b32b02) against actual release dates.

## Execution moves across providers

Follow the same build, test and promotion task through Dagger and Earthly. Identify what still depends on the CI provider.
