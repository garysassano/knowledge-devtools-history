# CI/CD — from build servers to portable pipelines

[All categories](../../README.md) · [Compare tools](README.md)

Follow one task through the tools: a commit to a web service must be built, tested, packaged once as an artifact, deployed to staging and then promoted to production. Early tools answered “did this commit build?”. Later tools also answered “which build reached production, and how do I describe that without rewriting it for every repository and every provider?”.

## Generations

The generations are editorial. They describe ideas, not a strict sequence: GoCD modelled delivery pipelines years before most services stored pipelines in the repository.

| Generation               | Where the pipeline lives                           | What changed                                                                                            | Cost that remains                                                              |
| ------------------------ | -------------------------------------------------- | ------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------ |
| G1 · Build servers       | Jobs configured on a central server                | CruiseControl, Hudson/Jenkins, TeamCity and Bamboo built every commit and reported failures quickly     | Job configuration lived in the server, not with the code; promotion was ad hoc |
| G2 · Delivery pipelines  | A modelled sequence of stages on the server        | Cruise/GoCD tracked one artifact through dependent stages to production                                 | Pipelines were still server configuration, shared by everyone                  |
| G3 · Pipeline as code    | A file in the repository                           | Travis CI, GitLab CI, the Jenkinsfile and Azure Pipelines versioned the pipeline with the code          | Every repository copied similar YAML, in a provider-specific dialect           |
| G4 · Reusable components | Repository files that reference shared components  | GitLab `include`, CircleCI orbs, GitHub Actions and GitLab’s CI/CD Catalog let teams share tested steps | Components are tied to one provider’s syntax and runtime                       |
| G5 · Portable pipelines  | Code run by an engine inside any CI job or locally | Dagger runs the same pipeline logic on a laptop and in any CI provider                                  | Triggers, secrets, runners and permissions still belong to the CI provider     |

Kubernetes-native delivery (Argo CD, Tekton) developed in parallel. These tools express pipelines or desired state as Kubernetes resources reconciled by controllers.

```mermaid
flowchart LR
  CC[CruiseControl] -->|"evolved into, new codebase"| Cruise
  Cruise -->|"renamed 2010"| GoCD[Go / GoCD]
  Hudson -->|"community renamed 2011"| Jenkins
  Jenkins -->|"Workflow plugin to Pipeline"| Jenkinsfile
  GitLabCI[GitLab CI] -->|"include, then components"| Catalog[GitLab CI/CD Catalog]
  Actions[GitHub Actions] -->|"composite actions, reusable workflows"| Reuse[Shared workflows]
  Docker -->|"same founders"| Dagger
  Earthly -->|"recommended migration, 2025"| Dagger
```

GoCD’s project status page describes the [CruiseControl-to-Cruise evolution](https://www.gocd.org/2023/02/13/gocd-project-status/). Dagger’s launch post introduces its authors as [the creators of Docker](https://dagger.io/blog/public-launch-announcement/). Earthly’s shutdown post names [Dagger as the alternative](https://earthly.dev/blog/shutting-down-earthfiles-cloud/).

## Build servers: did this commit build?

CruiseControl came out of ThoughtWorks; its [licence carries a 2001 ThoughtWorks copyright](https://cruisecontrol.sourceforge.net/license.html). GoCD’s maintainers call it [“the first continuous integration server”](https://www.gocd.org/2023/02/13/gocd-project-status/), a claim about influence that this history attributes to them rather than verifies. A server polled version control, ran the build and published the result, so integration problems surfaced within minutes instead of at the end of a project.

Kohsuke Kawaguchi [started Hudson in 2004 while at Sun Microsystems](https://community.jenkins.io/t/lets-thank-kohsuke-the-creator-of-jenkins/168), to stop breaking his team’s build. Its plugin model and simple web interface made it the default self-hosted server for many Java teams. After Oracle acquired Sun, the Hudson community [voted 214 to 14 on 2011-01-29 to rename the project Jenkins](https://www.jenkins.io/blog/2011/01/29/jenkins/); the announcement stressed that “Jenkins is not Oracle’s project”. [Jenkins 1.396, the first release under the new name, followed on 2011-02-02](https://www.jenkins.io/blog/2012/02/02/happy-birthday-jenkins/).

Commercial servers followed the same model. JetBrains made [TeamCity 1.0 generally available on 2006-10-02](https://blog.jetbrains.com/blog/2006/10/02/pr_021006tc/), and Atlassian released [Bamboo 1.0 on 2007-02-19](http://web.archive.org/web/20210124002557/https://www.atlassian.com/blog/archives/bamboo_10_released).

What became easier: every commit was built and tested, and the team saw a red build quickly. What remained hard: jobs were configured in the server’s user interface, so their history and review lived outside the repository. Deployment was another job chained after the build, often rebuilding the artifact rather than promoting the tested one.

## Delivery pipelines: which build reached production?

Thoughtworks Studios developed [Cruise in 2007 as a commercial, closed-source product](https://www.gocd.org/2023/02/13/gocd-project-status/), an evolution of CruiseControl that was designed around continuous delivery and complex workflows rather than single builds. It was renamed Go in 2010, later GoCD. Thoughtworks [announced on 2014-02-25 that Go would become open source under Apache 2.0](https://www.gocd.org/2014/02/25/go-moving-to-open-source/) and [published the source on 2014-04-24](https://www.gocd.org/2014/04/24/source-code-for-go-now-available/).

GoCD modelled stages, pipelines that depend on upstream pipelines, and artifacts that downstream stages fetch rather than rebuild. Its value stream map traced one commit to the environments it reached. That answered the release manager’s question directly.

| Task                            | Build server (G1)                                      | Delivery pipeline (G2)                                           |
| ------------------------------- | ------------------------------------------------------ | ---------------------------------------------------------------- |
| Build the web service           | One job per commit                                     | First stage of a pipeline                                        |
| Deploy to staging               | A separate job, often triggered after a build succeeds | A downstream stage that fetches the exact artifact from upstream |
| Promote to production           | Another job; may rebuild from source                   | A manual or automatic gate on the same artifact                  |
| Answer “what is in production?” | Correlate job numbers by hand                          | Read the value stream map                                        |

Two later products applied the staged model to cloud deployment. AWS made [CodePipeline generally available on 2015-07-09](https://aws.amazon.com/about-aws/whats-new/2015/07/aws-codepipeline-now-available/) as a managed service. Netflix [open-sourced Spinnaker on 2015-11-16](https://web.archive.org/web/2016/http://techblog.netflix.com/2015/11/global-continuous-delivery-with.html), after more than a year of internal use, as a multi-cloud delivery platform.

Funding for GoCD ended at Thoughtworks; the maintainers write that [GoCD has had no organisational backing since January 2021](https://www.gocd.org/2023/02/13/gocd-project-status/) and relies on a small volunteer group. It still publishes releases, most recently [26.2.0 in November 2026](https://github.com/gocd/gocd/releases/tag/26.2.0).

## Pipelines enter version control

Hosted services built for GitHub moved the pipeline definition into the repository. The Travis CI team [began work in 2011](https://www.travis-ci.com/blog/2019-01-23-travis-ci-joins-idera-inc/) on a hosted service configured by a `.travis.yml` file in each repository. [CircleCI was founded the same year](https://circleci.com/about/). Idera [acquired Travis CI on 2019-01-23](https://www.travis-ci.com/blog/2019-01-23-travis-ci-joins-idera-inc/), and from June 2021 [travis-ci.org was disabled](https://docs.travis-ci.com/user/migrate/open-source-repository-migration) in favour of travis-ci.com.

GitLab brought the pattern to self-hosted enterprise installations. [GitLab 8.0, released on 2015-09-22](https://web.archive.org/web/2022/https://about.gitlab.com/releases/2015/09/22/gitlab-8-0-released/), fully integrated the formerly separate GitLab CI application. The `.gitlab-ci.yml` file had arrived in GitLab 7.12 with a fallback to scripts stored in the database; 8.0 removed the fallback and built only branches that contained the file. Bitbucket followed with [Pipelines, in beta from 2016-05-24](https://www.atlassian.com/blog/bitbucket/introducing-bitbucket-pipelines-beta-continuous-delivery-built-within-bitbucket).

Jenkins adopted the pattern without breaking its existing jobs. The Workflow plugin [1.0 was published on 2014-11-25](https://repo.jenkins-ci.org/releases/org/jenkins-ci/plugins/workflow/workflow-aggregator/1.0/). [Jenkins 2.0, announced on 2016-04-26](https://www.jenkins.io/blog/2016/04/26/jenkins-20-is-here/), made that two-year effort the built-in pipeline capability, described in a Groovy-based Jenkinsfile. [Declarative Pipeline 1.0 followed on 2017-02-03](https://www.jenkins.io/blog/2017/02/03/declarative-pipeline-ga/). Microsoft launched [Azure Pipelines on 2018-09-10](https://azure.microsoft.com/en-us/blog/introducing-azure-devops/) with YAML definitions and hosted agents.

```groovy
// G3: the pipeline is reviewed and versioned with the code.
pipeline {
  agent any
  stages {
    stage('Build') { steps { sh 'make package' } }
    stage('Deploy to staging') { steps { sh './deploy staging' } }
  }
}
```

What became easier: pipeline changes were reviewed with code changes, and each branch could carry its own pipeline. What remained hard: fifty repositories meant fifty similar files, each in a provider’s own dialect.

## Pipelines become reusable

Reuse arrived on several platforms before GitHub Actions was generally available. GitLab [introduced the `include` keyword in GitLab 10.5 Premium in February 2018](https://web.archive.org/web/2022/https://about.gitlab.com/releases/2018/02/22/gitlab-10-5-released/). Its [documentation history](https://gitlab.com/gitlab-org/gitlab-foss/-/blob/v11.7.0/doc/ci/yaml/README.md#include) records the move to the free Core tier in 11.4 and support for GitLab-supplied templates and templates from other repositories in 11.7. CircleCI [launched orbs, shareable packages of configuration, in November 2018](https://circleci.com/blog/why-circleci-is-a-leader-in-the-forrester-wave-cloud-native-continuous-integration-tools-q3-2019-speed-scale-security-and-compliance/).

GitHub [opened a limited public beta of GitHub Actions on 2018-10-16](https://blog.github.com/changelog/2018-10-16-github-actions-limited-beta/), initially for connecting containers into workflows. It [added CI/CD with YAML workflows in a beta on 2019-08-08](https://blog.github.com/changelog/2019-08-08-updates-to-github-actions-limited-public-beta/) and [reached general availability on 2019-11-13](https://blog.github.com/changelog/2019-11-13-github-actions-is-generally-available/). Actions are published as repositories and referenced by version, so a public marketplace of building blocks formed around them. [Composite run steps followed on 2020-08-07](https://blog.github.com/changelog/2020-08-07-github-actions-composite-run-steps/) and [reusable workflows became generally available on 2021-11-29](https://blog.github.com/changelog/2021-11-29-github-actions-reusable-workflows-are-generally-available/).

GitLab moved from including files to versioned components. The [CI/CD Catalog entered beta in GitLab 16.7 on 2023-12-21](https://docs.gitlab.com/releases/16/gitlab-16-7-released/), and the Catalog, components and inputs [became generally available in GitLab 17.0 on 2024-05-16](https://about.gitlab.com/blog/ci-cd-catalog-goes-ga-no-more-building-pipelines-from-scratch/).

## Execution moves across providers

Dagger was founded by the creators of Docker (see the [Docker story](../deac/history.md#machines-vagrant-docker-and-compose)). Its [public launch on 2022-03-30](https://dagger.io/blog/public-launch-announcement/) described a portable devkit for CI/CD pipelines, written in CUE, that addressed “dev/CI drift” and “CI lock-in”. Pipelines run in containers through a Docker-compatible engine, so the same plan runs on a laptop and inside any CI job. Dagger then added SDKs for [Go on 2022-10-25](https://dagger.io/blog/go-sdk), [Python on 2022-11-08](https://dagger.io/blog/python-sdk) and [Node.js on 2022-11-16](https://dagger.io/blog/nodejs-sdk), and introduced [Dagger Functions on 2024-02-28](https://dagger.io/blog/introducing-dagger-functions) for packaging reusable pipeline code. A [1.0 beta on 2026-10-23](https://dagger.io/blog/dagger-10-beta/) widened the scope from a pipeline engine to a CI product, with remote execution and native GitHub integration, and [1.0.0 followed on 2026-12-21](https://github.com/dagger/dagger/releases/tag/v1.0.0). Dagger’s own label for this is “third-generation CI, after Jenkins and GitHub Actions”.

Earthly pursued a similar goal with a different interface. Its open-source build tool, first released as [v0.0.1 on 2020-03-12](https://github.com/earthly/earthly/releases/tag/v0.0.1), describes itself as “like Dockerfile and Makefile had a baby”. Earthly is a build definition run by an existing CI service, not a CI service itself. The company monetised remote BuildKit runners called Satellites, briefly offered Earthly CI ([shut down, as its founders explained on 2023-10-06](https://earthly.dev/blog/shutting-down-earthly-ci/)), and on 2025-04-16 [announced that Earthly Cloud and Satellites would stop on 2025-07-16](https://earthly.dev/blog/shutting-down-earthfiles-cloud/). The post pointed users to Dagger. The repository now states that Earthly is no longer actively maintained and points to a community fork, [EarthBuild](https://github.com/EarthBuild/earthbuild).

[act](https://github.com/nektos/act/releases/tag/v0.0.1), first released on 2019-01-15, offers a narrower kind of portability: it runs GitHub Actions workflows locally. The workflow linter [arbitre](../linting/history.md#scripts-and-workflows-get-linters) has done so too since its 2.5.0 release as jactionlint, inside an operating-system sandbox instead of containers.

Even with a portable engine, the CI provider still owns triggers, branch protection and status checks, secrets and identity federation, runner capacity and caching. Portability moves the build logic, not the whole delivery system.

## Runners are a separate layer

Who runs a job and how a pipeline is written are different choices. GitHub-hosted runners, self-hosted runners and third-party runner platforms such as Blacksmith, Depot and RunsOn execute jobs for an existing CI service; Earthly Satellites played the same role for Earthly builds. They change cost, speed and caching, not the pipeline model, so they are not generations here. Operational guidance for runners lives in [knowledge-cicd](https://github.com/garysassano/knowledge-cicd/blob/main/topics/github-actions/runners.md).

## Kubernetes-native delivery

Two Kubernetes projects treated delivery as resources reconciled by controllers. [Argo CD 0.1.0](https://github.com/argoproj/argo-cd/releases/tag/v0.1.0) shipped on 2018-03-13, continuously syncing clusters to manifests in Git. [Tekton Pipelines 0.1.0](https://github.com/tektoncd/pipeline/releases/tag/v0.1.0) shipped on 2019-02-20, defining tasks and pipelines as custom resources that other CI products could build on. They run alongside G3 and G4 services rather than replacing them.
