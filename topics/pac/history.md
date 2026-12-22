# Policy as Code — history

[All categories](../../README.md) · [Choose a tool](README.md)

Policy as code moves rules about who may do what, and which changes are allowed, out of documents, consoles and application `if` statements into files that are versioned, reviewed, tested and evaluated by an engine. The same rule has been written in XML for a standard decision point, in a general-purpose policy language, and in authorization languages designed so that tools can reason about the policies themselves.

## Generations

Generations are editorial, overlap, and do not imply that later tools replaced earlier ones.

| Generation                                  | Representative tools                           | What changed                                                                                                              | What stayed hard                                                                        |
| ------------------------------------------- | ---------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------- |
| G1 · Access-control standards               | XACML                                          | A vendor-neutral model separates where policy is decided from where it is enforced                                        | Verbose XML, and few developers wrote it by hand                                        |
| G2 · Platform guardrails                    | AWS Config rules, Sentinel, Cloud Custodian    | Policy checks run inside one product or cloud, at the moment a change is made                                             | Each platform has its own language and engine                                           |
| G3 · General-purpose policy engines         | Open Policy Agent, Conftest                    | One engine and language (Rego) decide for any system that sends it JSON                                                   | Rego is powerful but unfamiliar, and policies are hard to analyze as a whole            |
| Parallel · Kubernetes admission             | Gatekeeper, Kyverno, ValidatingAdmissionPolicy | Cluster changes are checked when the API server admits them                                                               | Webhooks add latency and failure modes; built-in CEL rules cover simpler cases          |
| Parallel · Configuration scanners           | tfsec, Checkov, CloudFormation Guard           | Infrastructure files are checked in CI against ready-made rules                                                           | Scanners judge files, not the running system                                            |
| Parallel · Relationship-based authorization | SpiceDB, OpenFGA                               | Permissions are computed from stored relationships between users, groups and objects                                      | Every relationship change must reach the store, and request context fits less naturally |
| G4 · Analyzable authorization               | Cedar, Amazon Verified Permissions, Dogwood    | A deliberately limited language lets tools validate and reason about policies; Dogwood adds session history for AI agents | Expressiveness is traded away on purpose, and temporal rules depend on recorded history |

```mermaid
flowchart LR
  OPA[Open Policy Agent] -->|"Rego in CI"| Conftest
  OPA -->|"Rego at Kubernetes admission"| Gatekeeper
  Kyverno -->|"YAML policies at admission"| K8s[Kubernetes API server]
  Gatekeeper --> K8s
  VAP[ValidatingAdmissionPolicy] -->|"CEL built in, 1.30"| K8s
  tfsec -->|"checks moved into"| Trivy
  Zanzibar[Google Zanzibar paper] -->|"implemented by"| SpiceDB
  Zanzibar -->|"inspired"| OpenFGA
  Cedar -->|"managed service"| AVP[Amazon Verified Permissions]
  Cedar -->|"extended by, 2026"| Dogwood
  Dogwood -->|"lowers to"| Cedar
  Cedar -->|"language of"| AgentCore[AgentCore Policy]
  Dogwood -->|"supported in"| AgentCore
```

## Access-control standards: XACML

OASIS approved the [eXtensible Access Control Markup Language 1.0 as a standard on 2003-02-18](http://www.oasis-open.org/committees/download.php/2406/oasis-xacml-1.0.pdf), followed by [2.0 on 2005-02-01 and 3.0 on 2013-01-22](https://docs.oasis-open.org/xacml/3.0/xacml-3.0-core-spec-os-en.html). XACML named parts that recur in later engines: a policy enforcement point (PEP) asks a policy decision point (PDP) whether a request is allowed, and the PDP evaluates policies written separately from the application. The [OASIS committee](https://groups.oasis-open.org/communities/tc-community-home2?CommunityKey=67afe552-0921-49b7-9a85-018dc7d3ef1d), since renamed after its successor model ACAL, is drafting XACML 4.0 as the XML form of that model, next to JSON (JACAL) and YAML (YACAL) forms. It says the redesign addresses “the XML dependency and structural complexity that made XACML harder to adopt”.

The cost was the notation. A rule that a user may read documents belonging to their own team looks like this in XACML 3.0:

```xml
<Policy PolicyId="team-documents" Version="1.0"
    RuleCombiningAlgId="urn:oasis:names:tc:xacml:3.0:rule-combining-algorithm:deny-overrides">
  <Target/>
  <Rule RuleId="read-own-team" Effect="Permit">
    <Target>
      <AnyOf><AllOf>
        <Match MatchId="urn:oasis:names:tc:xacml:1.0:function:string-equal">
          <AttributeValue DataType="http://www.w3.org/2001/XMLSchema#string">read</AttributeValue>
          <AttributeDesignator MustBePresent="true"
              Category="urn:oasis:names:tc:xacml:3.0:attribute-category:action"
              AttributeId="urn:oasis:names:tc:xacml:1.0:action:action-id"
              DataType="http://www.w3.org/2001/XMLSchema#string"/>
        </Match>
      </AllOf></AnyOf>
    </Target>
    <Condition>
      <Apply FunctionId="urn:oasis:names:tc:xacml:1.0:function:string-at-least-one-member-of">
        <AttributeDesignator MustBePresent="true"
            Category="urn:oasis:names:tc:xacml:1.0:subject-category:access-subject"
            AttributeId="urn:example:team" DataType="http://www.w3.org/2001/XMLSchema#string"/>
        <AttributeDesignator MustBePresent="true"
            Category="urn:oasis:names:tc:xacml:3.0:attribute-category:resource"
            AttributeId="urn:example:team" DataType="http://www.w3.org/2001/XMLSchema#string"/>
      </Apply>
    </Condition>
  </Rule>
</Policy>
```

## Platform guardrails: Config rules, Sentinel and Cloud Custodian

Cloud providers could check what was already deployed. AWS [previewed Config rules on 2015-10-07](https://aws.amazon.com/blogs/aws/aws-config-rules-dynamic-compliance-checking-for-cloud-resources/): AWS Config already recorded how resources were configured, and a rule, managed by AWS or written as a Lambda function, now judged each recorded change.

As infrastructure moved into code, its owners added checks at the point of change. HashiCorp [released Sentinel at HashiConf on 2017-09-19](https://www.hashicorp.com/blog/sentinel-announcement-policy-as-code-framework) as “an embedded policy as code framework in the HashiCorp Enterprise products”. Sentinel was built into Terraform Enterprise, Vault Enterprise, Consul Enterprise and Nomad Enterprise, not into the open-source tools, so a Sentinel policy is tied to HashiCorp’s commercial products.

Capital One also worked on the deployed side, and added the remedy. [Cloud Custodian](https://www.capitalone.com/tech/cloud/cloud-custodian-cncf-donation/), which the company launched in 2016, describes in YAML which deployed cloud resources break a rule and what to do about them, such as tagging, stopping or deleting them. Its [earliest GitHub release is 0.8.4 on 2016-04-29](https://github.com/cloud-custodian/cloud-custodian/releases/tag/0.8.4). [CNCF accepted it on 2020-06-25 and moved it to incubation on 2022-09-14](https://www.cncf.io/projects/cloud-custodian/).

## General-purpose policy engines: Open Policy Agent

The creators of Open Policy Agent, Teemu Koponen, Tim Hinrichs and Torin Sandall, worked at Styra and describe the project as a [“decade-long mission of delivering an open source solution to unifying policy across the cloud-native stack”](https://www.openpolicyagent.org/blog/note-from-teemu-tim-and-torin-to-the-open-policy-agent-community-2dbbfe494371). [OPA 0.1.0 shipped on 2016-07-14](https://github.com/open-policy-agent/opa/releases/tag/v0.1.0). Instead of one product’s rules, OPA accepts any JSON input, evaluates it against policies in Rego, a language that [builds on Datalog](https://www.openpolicyagent.org/docs/policy-language), and returns a decision. The same rule as above, in Rego v1 syntax:

```rego
package documents

default allow := false

allow if {
	input.action == "read"
	input.user.team == input.document.team
}
```

Because OPA reads JSON, the same engine spread to several enforcement points. [Conftest 0.1.0 (2019-03-30)](https://github.com/open-policy-agent/conftest/releases/tag/v0.1.0) runs Rego against configuration files in CI, and [Gatekeeper](https://github.com/open-policy-agent/gatekeeper/releases/tag/v3.0.0) runs it at Kubernetes admission. [CNCF accepted OPA on 2018-03-29, moved it to incubation on 2019-04-02 and graduated it on 2021-01-29](https://www.cncf.io/projects/open-policy-agent-opa/). [OPA 1.0](https://github.com/open-policy-agent/opa/releases/tag/v1.0.0), released on 2024-12-20, made the Rego v1 syntax shown above the default.

In August 2025 the creators [announced that they and many Styra team members had joined Apple](https://www.openpolicyagent.org/blog/note-from-teemu-tim-and-torin-to-the-open-policy-agent-community-2dbbfe494371), an OPA user. OPA stayed a CNCF graduated project with unchanged governance and licence, and the community process began to move Styra’s Enterprise OPA distribution, a new OPA Control Plane, SDKs and the Regal linter into the CNCF OPA organization.

## Kubernetes admission: Gatekeeper, Kyverno and CEL

Kubernetes lets a webhook approve or reject every object before the API server stores it, and two projects built policy engines on that hook. Gatekeeper wraps Rego in Kubernetes constraint templates; its [3.0.0 pre-release appeared on 2019-04-17 and its first stable release, 3.1.0, on 2020-08-29](https://github.com/open-policy-agent/gatekeeper/releases/tag/v3.1.0). Nirmata’s Kyverno chose to write policies as Kubernetes YAML resources instead of a new language; [0.1.0 shipped on 2019-05-24](https://github.com/kyverno/kyverno/releases/tag/v0.1.0), and [CNCF accepted it on 2020-11-10, moved it to incubation on 2022-07-13 and graduated it on 2026-03-16](https://www.cncf.io/projects/kyverno/), [announced on 2026-03-24](https://www.cncf.io/announcements/2026/03/24/cloud-native-computing-foundation-announces-kyvernos-graduation/).

Kubernetes itself then absorbed the simplest cases. [ValidatingAdmissionPolicy became generally available in Kubernetes 1.30](https://kubernetes.io/blog/2024/04/24/validating-admission-policy-ga/) as a “declarative alternative to validating admission webhooks”: rules are Common Expression Language (CEL) expressions evaluated inside the API server, so no separate webhook has to stay available. That feature validates only. Its counterpart, MutatingAdmissionPolicy, [became stable in Kubernetes 1.36 on 2026-04-22](https://kubernetes.io/blog/2026/04/22/kubernetes-v1-36-release/), so simple mutations no longer need a webhook either. Gatekeeper and Kyverno still audit resources already in the cluster, and Kyverno can generate new ones.

## Configuration scanners

A parallel line checks infrastructure files before anything is deployed, using large libraries of ready-made rules rather than policies each team writes. [tfsec 0.1.0 (2019-03-05)](https://github.com/aquasecurity/tfsec/releases/tag/v0.1.0) scanned Terraform; Aqua Security later [consolidated its checks into Trivy](https://github.com/aquasecurity/tfsec#-tfsec-to-trivy-migration). Bridgecrew’s [Checkov reached PyPI on 2019-12-09](https://pypi.org/project/checkov/1.0.27/), and Palo Alto Networks [completed its acquisition of Bridgecrew on 2021-03-02](https://www.paloaltonetworks.com/company/press/2021/palo-alto-networks-completes-acquisition-of-bridgecrew). AWS published [CloudFormation Guard 0.5.0 beta on 2020-06-16](https://github.com/aws-cloudformation/cloudformation-guard/releases/tag/v0.5.0-beta) for its own templates. Conftest sits between the two lines: it scans files, but with policies written in Rego.

## Relationship-based authorization: Zanzibar, SpiceDB and OpenFGA

Some questions are awkward as rules. Whether a user may read a document can depend on a folder it sits in, a group the folder is shared with and a team nested in that group. Google described its answer in the [Zanzibar paper at USENIX ATC 2019](https://www.usenix.org/conference/atc19/presentation/pang): a global service that stores access control lists as relationships and evaluates them for products such as Calendar and Cloud.

Authzed [open-sourced SpiceDB 1.0.0 on 2021-09-30](https://github.com/authzed/spicedb/releases/tag/v1.0.0), calling it the most faithful implementation of Zanzibar outside Google. [OpenFGA 0.1.0 followed on 2022-06-10](https://github.com/openfga/openfga/releases/tag/v0.1.0); [CNCF accepted it on 2022-09-14 and moved it to incubation on 2025-10-28](https://www.cncf.io/projects/openfga/). In OpenFGA’s modelling language the team-documents rule is a relationship, not a condition:

```text
model
  schema 1.1

type user

type team
  relations
    define member: [user]

type document
  relations
    define team: [team]
    define can_read: member from team
```

What became easier: sharing, nesting and “list everything this user can see” use one stored graph. What remained hard: the application must write every relationship change to that store and reason about how fresh an answer is.

## Analyzable authorization: Cedar and Dogwood

AWS [open-sourced the Cedar policy language and authorization engine on 2023-05-10](https://aws.amazon.com/about-aws/whats-new/2023/05/cedar-open-source-language-access-control/). Cedar narrows its scope to application authorization, with principals, actions and resources built in, and AWS developed it with a “verification-guided development process”, formally modelling the authorization engine. The team-documents rule becomes:

```cedar
permit (
  principal,
  action == Action::"read",
  resource
)
when { principal.team == resource.team };
```

Compared with Rego, Cedar gives up general computation so that policies can be validated against a schema and analyzed by automated reasoning; AWS later called it [“fast, readable, and analyzable”](https://aws.amazon.com/blogs/opensource/introducing-dogwood-runtime-verification-for-ai-agents/). [Amazon Verified Permissions](https://aws.amazon.com/about-aws/whats-new/2023/06/amazon-verified-permissions-generally-available/), a managed Cedar service, became generally available on 2023-06-13, and [CNCF accepted Cedar as a sandbox project on 2025-10-08](https://www.cncf.io/projects/cedar/).

AI agents reopened the question of what a policy can see. Amazon Bedrock AgentCore added [Policy in preview on 2025-12-02](https://aws.amazon.com/about-aws/whats-new/2025/12/amazon-bedrock-agentcore-policy-evaluations-preview/), intercepting every tool call and evaluating Cedar policies, which can be drafted in natural language and converted to Cedar. Cedar decides each request alone, so it cannot say “only after an approval earlier in this session”. AWS [open-sourced Dogwood on 2026-08-06](https://aws.amazon.com/blogs/opensource/introducing-dogwood-runtime-verification-for-ai-agents/) under Apache 2.0 to add that: Dogwood is based on temporal logic and [“a superset of Cedar: every valid Cedar policy is also a valid Dogwood policy”](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/policy-core-concepts.html). AgentCore Policy supports it, with [temporal windows of at most 24 hours](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/policy-temporal.html). An example from the [Dogwood repository](https://github.com/dogwood-policy/dogwood) allows reads only within an hour of a login:

```text
@id("read_after_login")
permit (
    principal,
    action == Drupe::Action::"Read",
    resource
)
when temporal {
    formerly within 1h Drupe::Action::"Login"::request{ input.user: context.input.user }
};
```

The repository’s reference interpreter lowers such a policy to standard Cedar, turning each temporal condition into a context value that the runtime fills from recorded events:

```text
@id("read_after_login")
permit(principal, action == Drupe::Action::"Read", resource) when { context.policy_0__temporal_0 };
```

The repository marks the interpreter as not intended for production; its first tagged release, v1.0, followed on [2026-10-13](https://github.com/dogwood-policy/dogwood/releases/tag/v1.0).
