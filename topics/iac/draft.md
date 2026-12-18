# Infrastructure as Code

[All histories](../../README.md)

Consider adding a web server. A configuration manager can keep its web service running. A cloud template can also create its network and load balancer. A library can package that entire arrangement as a single construct for every team to use.

## Generations

| Generation                    | What the author describes                        | What changed                                                                                                | Cost that remains                                                      |
| ----------------------------- | ------------------------------------------------ | ----------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------- |
| G1 · Host policy              | Files, users and services on an existing machine | CFEngine, Puppet, Chef and Ansible helped teams converge machines on a shared configuration.                | The machines and network still need to exist.                          |
| G2 · Cloud resource graphs    | Resources and references between them            | CloudFormation and Terraform let the engine order operations and track infrastructure across updates.       | Teams must understand state, replacement and provider behavior.        |
| G3 · Infrastructure libraries | Functions, classes and reusable components       | Pulumi, AWS CDK and CDKTF made language tooling and package ecosystems available to infrastructure authors. | A short program can still produce a large, surprising deployment plan. |

[Adam Ruka](https://www.endoflineblog.com/history-and-future-of-infrastructure-as-code) groups tools by provisioning target and authoring language. [Nordhero](https://www.nordhero.com/posts/10-years-iac/) follows the cloud and serverless ecosystem more closely. The generations here separate the language an author writes from the engine that carries out a change.

## Release timeline

| Date and source                                                                                                                      | Tool and event                                         | Historical significance                                                                                                              |
| ------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------ |
| [1993](https://cfengine.com/blog/2023/cfengine-3-23-released-anniversary/)                                                           | CFEngine initial release                               | Host policy predates public cloud provisioning by many years.                                                                        |
| [2011-02-25](https://aws.amazon.com/about-aws/whats-new/2011/02/25/introducing-aws-cloudformation/)                                  | AWS CloudFormation launch                              | A template describes a collection of AWS resources managed as a stack.                                                               |
| [2014-07-28](https://www.hashicorp.com/en/blog/terraform-announcement)                                                               | Terraform announcement                                 | A common workflow combines resources across providers and previews changes.                                                          |
| [2018-06-18](https://www.pulumi.com/newsroom/pulumi-launches-cloud-development-platform-to-help-teams-get-code-to-the-cloud-faster/) | Pulumi public launch                                   | Application languages can describe resources for Pulumi's deployment engine.                                                         |
| [2019-07-11](https://aws.amazon.com/blogs/aws/aws-cloud-development-kit-cdk-typescript-and-python-are-now-generally-available/)      | AWS CDK general availability for TypeScript and Python | Constructs generate CloudFormation templates.                                                                                        |
| [2020-07-16](https://www.hashicorp.com/en/blog/cdk-for-terraform-enabling-python-and-typescript-support)                             | CDK for Terraform (CDKTF) community preview            | TypeScript and Python programs gain access to Terraform providers and modules.                                                       |
| [2022-07-26](https://github.com/hashicorp/terraform-cdk/releases/tag/v0.12.0)                                                        | CDKTF 0.12.0 release                                   | HashiCorp [announced general availability on August 1](https://www.hashicorp.com/en/blog/cdk-for-terraform-now-generally-available). |
| [2025-12-10](https://github.com/hashicorp/terraform-cdk#sunset-notice)                                                               | HashiCorp ends CDKTF maintenance                       | The source remains available for community forks.                                                                                    |
| [2026-02-18](https://github.com/open-constructs/cdk-terrain/releases/tag/v0.22.0)                                                    | CDK Terrain (CDKTN) 0.22.0                             | First release under the new project name. Packages move from `cdktf` to `cdktn` while legacy configuration keys remain supported.    |

## Following a deployment through the tools

```mermaid
flowchart LR
  AWSCDK[AWS CDK] -->|synthesizes templates for| CF[AWS CloudFormation]
  CDKTF -->|synthesizes configuration for| TF[Terraform]
  CDKTF -->|community fork| CDKTN[CDK Terrain]
  CDKTN -->|synthesizes configuration for| TF
  CDKTN -->|also supports| OT[OpenTofu]
  Program[Pulumi program] -->|registers resources with| Engine[Pulumi engine]
```

[CDK Terrain](https://github.com/open-constructs/cdk-terrain) illustrates why a change of maintainer deserves a timeline entry even when the generation stays the same. A team migrating its TypeScript imports can keep its construct model and logical IDs. Choosing a different deployment engine is a separate decision.
