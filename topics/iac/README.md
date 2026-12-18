# Infrastructure as Code — tool selection

[Read the history](history.md) · [All categories](../../README.md)

Draft in chronological order. Each date identifies the milestone shown.

| Date                                                                                                                                 | Tool           | Milestone                    | Generation           | Choose when                                                                                          |
| ------------------------------------------------------------------------------------------------------------------------------------ | -------------- | ---------------------------- | -------------------- | ---------------------------------------------------------------------------------------------------- |
| [1993](https://cfengine.com/blog/2023/cfengine-3-23-released-anniversary/)                                                           | CFEngine       | Initial release              | G1 · Host policy     | Enforcing configuration across existing hosts                                                        |
| [2011-02-25](https://aws.amazon.com/about-aws/whats-new/2011/02/25/introducing-aws-cloudformation/)                                  | CloudFormation | Launch                       | G2 · Resource graphs | Managing AWS stacks with native templates                                                            |
| [2014-07-28](https://www.hashicorp.com/en/blog/terraform-announcement)                                                               | Terraform      | Announcement                 | G2 · Resource graphs | Planning changes across providers in one configuration                                               |
| [2018-06-18](https://www.pulumi.com/newsroom/pulumi-launches-cloud-development-platform-to-help-teams-get-code-to-the-cloud-faster/) | Pulumi         | Public launch                | G3 · Libraries       | Defining resources in application code with Pulumi’s engine                                          |
| [2019-07-11](https://aws.amazon.com/blogs/aws/aws-cloud-development-kit-cdk-typescript-and-python-are-now-generally-available/)      | AWS CDK        | TypeScript and Python GA     | G3 · Libraries       | Generating CloudFormation templates from constructs                                                  |
| [2020-07-16](https://www.hashicorp.com/en/blog/cdk-for-terraform-enabling-python-and-typescript-support)                             | CDKTF          | Community preview            | G3 · Libraries       | [Archived](https://github.com/hashicorp/terraform-cdk#sunset-notice). See CDK Terrain for migration. |
| [2026-02-18](https://github.com/open-constructs/cdk-terrain/releases/tag/v0.22.0)                                                    | CDK Terrain    | First CDKTN release (0.22.0) | G3 · Libraries       | Continuing an existing CDKTF codebase                                                                |
