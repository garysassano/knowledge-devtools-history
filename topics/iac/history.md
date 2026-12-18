# Infrastructure as Code — how the approach changed

[All histories](../../README.md)
[Compare tools](README.md)

Consider adding a web server. A configuration manager can keep its web service running. A cloud template can also create its network and load balancer. A library can package that entire arrangement as a single construct for every team to use.

## Generations

| Generation                    | What the author describes                        | What changed                                                                                                | Cost that remains                                                      |
| ----------------------------- | ------------------------------------------------ | ----------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------- |
| G1 · Host policy              | Files, users and services on an existing machine | CFEngine, Puppet, Chef and Ansible helped teams converge machines on a shared configuration.                | The machines and network still need to exist.                          |
| G2 · Cloud resource graphs    | Resources and references between them            | CloudFormation and Terraform let the engine order operations and track infrastructure across updates.       | Teams must understand state, replacement and provider behavior.        |
| G3 · Infrastructure libraries | Functions, classes and reusable components       | Pulumi, AWS CDK and CDKTF made language tooling and package ecosystems available to infrastructure authors. | A short program can still produce a large, surprising deployment plan. |

[Adam Ruka](https://www.endoflineblog.com/history-and-future-of-infrastructure-as-code) groups tools by provisioning target and authoring language. [Nordhero](https://www.nordhero.com/posts/10-years-iac/) follows the cloud and serverless ecosystem more closely. The generations here separate the language an author writes from the engine that carries out a change.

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

## How CDKTF changed hands

HashiCorp released [CDKTF 0.12.0](https://github.com/hashicorp/terraform-cdk/releases/tag/v0.12.0) on July 26, 2022 and [announced general availability](https://www.hashicorp.com/en/blog/cdk-for-terraform-now-generally-available) six days later. Teams could keep their Terraform providers while organizing resources into reusable components in a familiar programming language.

On December 10, 2025, [HashiCorp ended maintenance](https://github.com/hashicorp/terraform-cdk#sunset-notice). The company said adoption had fallen short of its expectations and chose to concentrate on Terraform core. Teams with existing constructs faced a practical question. Could they keep their code and still receive compatibility fixes?

The [community fork](https://github.com/open-constructs/cdk-terrain) carried the model forward. Its [first CDK Terrain release](https://github.com/open-constructs/cdk-terrain/releases/tag/v0.22.0) changed package names while preserving logical IDs and support for legacy configuration keys. That continuity is why both tools occupy G3 in the comparison.
