# Infrastructure as Code — from host policy to infrastructure libraries

[All categories](../../README.md) · [Compare tools](README.md)

Follow one task through the tools: run a web service behind a load balancer. A configuration manager keeps the web server installed and running on hosts that already exist. A cloud template also creates the network, the load balancer and the hosts. A library packages that whole arrangement as one component that other teams can reuse. Each step removed a manual task and introduced a new thing to understand.

## Generations

The generations here are editorial. They overlap in time, and every generation is still in use.

| Generation                    | What the author describes                        | What changed                                                                                                      | Cost that remains                                                                                 |
| ----------------------------- | ------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------- |
| G1 · Host configuration       | Files, packages, users and services on a machine | CFEngine, Puppet, Chef, Salt and Ansible converge many hosts on a shared, versioned definition                    | The machines and network must already exist. Drift between runs is only corrected on the next run |
| G2 · Cloud resource graphs    | Cloud resources and references between them      | CloudFormation, ARM templates and Terraform order operations from a dependency graph and record what they created | Teams must understand state, replacement and each provider’s behaviour                            |
| G3 · Infrastructure libraries | Functions, classes and reusable components       | Pulumi, AWS CDK and CDKTF bring language tooling, testing and package ecosystems to infrastructure                | A short program can still produce a large, surprising plan. Abstractions leak                     |

Two lineages ran alongside these rather than after them. Serverless frameworks (Serverless Framework, AWS SAM) packaged functions with their events. Control planes (Crossplane) exposed cloud resources as Kubernetes APIs that reconcile continuously.

```mermaid
flowchart LR
  CFEngine -->|"most influential predecessor (Kanies)"| Puppet
  Puppet -->|"soft fork, 2025"| OpenVox
  Func -->|"concepts carried over (DeHaan)"| Ansible
  SAM[AWS SAM] -->|"transforms to"| CloudFormation
  CDK[AWS CDK] -->|"synthesizes to"| CloudFormation
  Bicep -->|"compiles to"| ARM[ARM templates]
  CDKTF -->|"synthesizes to"| Terraform
  CDKTF -->|"community continuation, 2026"| CDKTN[CDK Terrain]
  CDKTN -->|"synthesizes to"| Terraform
  CDKTN -->|"synthesizes to"| OpenTofu
  Terraform -->|"fork after licence change, 2023"| OpenTofu
  Pulumi[Pulumi program] -->|"registers resources with"| PulumiEngine[Pulumi engine]
```

Edges are documented relationships, not inferences from dates. The influence edges cite [Kanies’ account of Puppet](https://aosabook.org/en/v2/puppet.html) and [the Ansible origin story](https://opensource.com/article/21/2/ansible-origin-story).

## Host configuration: converging machines

[CFEngine was first released in 1993](https://cfengine.com/blog/2023/cfengine-3-23-released-anniversary/). It let an administrator describe what a host should look like and let an agent repair the difference, instead of running a script once and hoping nothing changed.

Puppet grew directly from that tradition. Luke Kanies, a CFEngine user who had rewritten its parser, wrote [Puppet’s first prototype in summer 2004 and worked on it full time from February 2005](https://aosabook.org/en/v2/puppet.html). He describes CFEngine as the open-source tool that most influenced it. His [“Puppet Beta Two” announcement](https://lists.gnu.org/archive/html/help-cfengine/2005-11/msg00170.html) went to the CFEngine mailing list on 2005-11-23. Puppet added a declarative resource model with explicit dependencies. Perforce [completed its acquisition of Puppet on 2022-05-18](https://www.perforce.com/press-releases/perforce-completes-acquisition-puppet). On 2024-11-07 Puppet [announced that from early 2025 it would ship new binaries and packages to a private, hardened location](https://www.puppet.com/blog/open-source-puppet-updates-2025), while the source stayed under the Apache 2.0 licence. The Vox Pupuli community then published [OpenVox 8.11 on 2025-01-21](https://voxpupuli.org/blog/2025/01/21/openvox-release/), a soft fork intended as a drop-in replacement that maintains downstream compatibility.

Opscode released Chef in January 2009; Adam Jacob’s [first-anniversary post](https://www.chef.io/blog/happy-birthday-chef) dates its first public release. Chef used Ruby as the configuration language, so cookbooks could use ordinary programming constructs. Progress [agreed to acquire Chef on 2020-09-08](https://www.progress.com/blogs/progress-to-acquire-chef), expecting the deal to close in October 2020.

Thomas Hatch [introduced Salt in March 2011](https://lists.archlinux.org/pipermail/arch-general/2011-March/019012.html). The [0.6.0 release notes](https://docs.saltproject.io/en/3006/topics/releases/0.6.0.html) describe a remote execution manager that “has reached initial functionality”; configuration states came later. The Salt Project records that [SaltStack was acquired by VMware in 2020, and VMware by Broadcom in 2023](https://docs.saltproject.io/en/latest/topics/about_salt_project.html).

Michael DeHaan, who had written Cobbler and Func, [designed Ansible to be SSH- and push-based, without management agents](https://opensource.com/article/21/2/ansible-origin-story). He [tagged release 0.0.1 on 2012-03-09](https://forum.ansible.com/t/release-0-0-1-tagged-for-purposes-of-enabling-package-review/11327) so Fedora packaging could begin. Red Hat [announced it would acquire Ansible on 2015-10-16](https://www.redhat.com/en/about/press-releases/red-hat-acquire-it-automation-and-devops-leader-ansible).

What became easier: a hundred web servers could share one definition, and a new one could be brought into line automatically. What remained hard: something still had to create the host, the network and the load balancer, and the tool only knew about the resources it was told to manage.

```puppet
# G1: the host exists; the tool keeps the web server present and running.
package { 'nginx': ensure => installed }
service { 'nginx': ensure => running, require => Package['nginx'] }
```

## Cloud resource graphs: describing the whole environment

[AWS CloudFormation launched on 2011-02-25](https://aws.amazon.com/about-aws/whats-new/2011/02/25/introducing-aws-cloudformation/). A template described AWS resources and their references, and the service worked out the order of creation, update and rollback. Azure followed with Resource Manager. Microsoft later wrote that [its launch “last year” introduced a JSON-based template language](https://azure.microsoft.com/en-us/blog/iaas-just-got-easier-again/), and the public preview of template deployments for compute, networking and storage followed on 2015-04-29. Microsoft later released [Bicep 0.1.1 alpha on 2020-08-28](https://github.com/Azure/bicep/releases/tag/v0.1.1-alpha), a smaller language that compiles to ARM JSON.

Google’s equivalent did not last. [Deployment Manager became generally available on 2015-08-06](https://cloudplatform.googleblog.com/2015/08/Deployment-Manager-is-Generally-Available-Deployments-Made-Easy.html), but Google later built [Infrastructure Manager](https://docs.cloud.google.com/infrastructure-manager/docs/overview), a managed service that runs Terraform. Deployment Manager [lost support on 2026-04-01 and will be turned down on 2027-06-30](https://cloud.google.com/deployment-manager/docs/deprecations).

HashiCorp took a provider-neutral path. Mitchell Hashimoto, creator of Vagrant, [announced HashiCorp on 2012-11-27](https://web.archive.org/web/2024/https://www.hashicorp.com/blog/announcing-hashicorp) to develop Vagrant full time (see the [Vagrant story](../deac/history.md#machines-vagrant-docker-and-compose)). [Terraform 0.1.0](https://github.com/hashicorp/terraform/tree/v0.1.0) was tagged on 2014-07-28, the date of [HashiCorp’s announcement](https://www.hashicorp.com/en/blog/terraform-announcement). Terraform’s plan step showed what would change across many providers before anything changed. Its state file recorded which real resource corresponded to each block. [Terraform 1.0](https://github.com/hashicorp/terraform/releases/tag/v1.0.0) followed on 2021-06-08.

```hcl
# G2: the configuration also creates the load balancer and its listener.
resource "aws_lb" "web" {
  name               = "web"
  load_balancer_type = "application"
  subnets            = var.public_subnet_ids
}

resource "aws_lb_listener" "http" {
  load_balancer_arn = aws_lb.web.arn
  port              = 80
  default_action {
    type             = "forward"
    target_group_arn = aws_lb_target_group.web.arn
  }
}
```

What became easier: one reviewed change could create a whole environment, and teams could see a plan before applying it. What remained hard: templates repeated themselves across services, custom languages had limited abstraction, and state became something teams had to protect and migrate.

## HashiCorp, the licence change and OpenTofu

On 2023-08-10 HashiCorp [moved Terraform from the Mozilla Public License to the Business Source License 1.1](https://web.archive.org/web/2024/https://www.hashicorp.com/blog/hashicorp-adopts-business-source-license). HashiCorp said the change would “ensure continued investment in its community” while it continued “providing open, freely available products”. The [OpenTF manifesto](https://opentofu.org/manifesto/) asked HashiCorp to reverse it. With no response by 2023-08-25, its signatories forked Terraform. They [made the repository public on 2023-09-05](https://opentofu.org/blog/the-opentofu-fork-is-now-available/), and the Linux Foundation [announced OpenTofu, previously named OpenTF, on 2023-09-20](https://www.linuxfoundation.org/press/announcing-opentofu). [OpenTofu 1.6.0](https://github.com/opentofu/opentofu/releases/tag/v1.6.0) reached [general availability on 2024-01-10](https://www.linuxfoundation.org/press/opentofu-announces-general-availability).

IBM [agreed to acquire HashiCorp on 2024-04-24](https://newsroom.ibm.com/2024-04-24-IBM-to-Acquire-HashiCorp-Inc-Creating-a-Comprehensive-End-to-End-Hybrid-Cloud-Platform) and [completed the acquisition on 2025-02-27](https://newsroom.ibm.com/2025-02-27-ibm-completes-acquisition-of-hashicorp,-creates-comprehensive,-end-to-end-hybrid-cloud-platform) for an enterprise value of $6.4 billion. The licence change did not alter Terraform’s generation, but it split one ecosystem into two stewards with a shared heritage. A team choosing between them now weighs licence, governance and feature divergence, not the programming model.

## Infrastructure libraries: synthesis versus deployment

[Pulumi launched on 2018-06-18](https://www.pulumi.com/newsroom/pulumi-launches-cloud-development-platform-to-help-teams-get-code-to-the-cloud-faster/) and [released 1.0 on 2019-09-05](https://www.pulumi.com/blog/pulumi-1-0/). A Pulumi program registers resources with Pulumi’s own engine while it runs, so the language and the deployment engine come from the same project.

AWS took the other route. [AWS CDK 0.8.0](https://github.com/aws/aws-cdk/releases/tag/v0.8.0) appeared on 2018-07-31 and was [announced as a developer preview on 2018-08-27](https://aws.amazon.com/blogs/developer/aws-cdk-developer-preview/). [TypeScript and Python became generally available on 2019-07-11](https://aws.amazon.com/blogs/aws/aws-cloud-development-kit-cdk-typescript-and-python-are-now-generally-available/), and [CDK v2](https://github.com/aws/aws-cdk/releases/tag/v2.0.0) shipped on 2021-12-02. A CDK program does not deploy anything itself. It synthesizes a CloudFormation template, and CloudFormation performs the deployment.

```typescript
// G3: a construct expands into the service, load balancer, listener, roles and security groups.
new ecsPatterns.ApplicationLoadBalancedFargateService(this, "Web", {
  taskImageOptions: { image: ecs.ContainerImage.fromRegistry("nginx") },
});
```

Those few lines synthesize hundreds of lines of template. Reviewers have to read the synthesized diff, not just the program, to know what will change. That gap between a short program and a long plan is the cost this generation carries.

HashiCorp applied the same synthesis model to Terraform. [CDK for Terraform entered community preview on 2020-07-16](https://www.hashicorp.com/en/blog/cdk-for-terraform-enabling-python-and-typescript-support), using the construct programming model from AWS CDK to emit Terraform JSON. Teams kept Terraform providers and state while writing TypeScript or Python.

### How CDKTF changed hands

HashiCorp released [CDKTF 0.12.0](https://github.com/hashicorp/terraform-cdk/releases/tag/v0.12.0) on 2022-07-26 and [announced general availability](https://www.hashicorp.com/en/blog/cdk-for-terraform-now-generally-available) on 2022-08-01. On 2025-12-10, [HashiCorp archived the project](https://github.com/hashicorp/terraform-cdk#sunset-notice). The sunset notice says CDKTF “did not find product-market fit at scale” and that HashiCorp, now an IBM company, would focus on Terraform core. It encouraged community forks.

Teams with existing constructs faced a practical question: could they keep their code and still receive compatibility fixes? The Open Constructs community answered with [CDK Terrain](https://github.com/open-constructs/cdk-terrain). Its [first release, 0.22.0, on 2026-02-18](https://github.com/open-constructs/cdk-terrain/releases/tag/v0.22.0), renamed the packages while preserving logical IDs and legacy configuration keys, and it targets both Terraform and OpenTofu. The programming model survived the change of steward, so both tools sit in G3. What changed was who maintains compatibility with the engines underneath.

## Parallel lineages

**Serverless frameworks.** [Serverless Framework 1.0.0](https://github.com/serverless/serverless/releases/tag/v1.0.0) shipped on 2016-10-12. AWS answered with the [Serverless Application Model on 2016-11-18](https://aws.amazon.com/blogs/compute/introducing-simplified-serverless-application-deplyoment-and-management/), a CloudFormation transform. Both describe an application’s functions and events at a higher level, then compile to the provider’s resource graph. They are an abstraction over G2, not a separate engine.

**Control planes.** Upbound [announced Crossplane on 2018-12-04](https://www.upbound.io/blog/introducing-crossplane-open-source-multicloud-control-plane) and released [0.1.0](https://github.com/crossplane/crossplane/releases/tag/v0.1.0) the same day, followed by [1.0 on 2020-12-15](https://github.com/crossplane/crossplane/releases/tag/v1.0.0). Crossplane keeps reconciling resources through Kubernetes controllers instead of applying a plan once. Platform teams compose those resources into their own APIs. It [moved to CNCF incubation in 2021](https://www.cncf.io/blog/2021/09/14/crossplane-moves-from-sandbox-to-cncf-incubator) and [graduated on 2025-11-06](https://www.cncf.io/announcements/2025/11/06/cloud-native-computing-foundation-announces-graduation-of-crossplane/).
