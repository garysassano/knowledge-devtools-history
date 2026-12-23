# AI coding agents — history

[All categories](../../README.md) · [Choose a tool](README.md)

Follow one bug report through the tools: “the total is wrong when the basket is empty”. Somebody has to find the code, change it, run the tests and propose the fix. In five years, tools moved from finishing the line you were typing to returning a pull request. At each step the developer wrote less and reviewed more.

## Generations

Generations are editorial, overlap, and do not imply that later tools replaced earlier ones.

| Generation                      | Representative tools                            | What changed                                                   | What stayed hard                                          |
| ------------------------------- | ----------------------------------------------- | -------------------------------------------------------------- | --------------------------------------------------------- |
| G1 · Completion                 | GitHub Copilot in 2021                          | A model suggests the next lines in the editor                  | The developer still finds the place and checks the result |
| G2 · Chat that edits files      | aider                                           | A request in plain language becomes a change across files      | The developer runs the tests and reports the errors back  |
| G3 · Editor and terminal agents | Cursor, Cline, Claude Code, Codex CLI, OpenCode | The model works in a loop: read, edit, run, look at the result | It acts with your permissions on your machine             |
| G4 · Background agents          | Devin, Codex in the cloud, Copilot coding agent | A task runs on its own machine and returns a pull request      | Review becomes the bottleneck                             |

```mermaid
flowchart LR
  Codex2021["Codex model, 2021"] -->|"powered"| Copilot["GitHub Copilot"]
  Cline -->|"forked as"| Roo["Roo Code"]
  OpenCodeGo["opencode-ai/opencode"] -->|"continues as"| Crush
  GeminiCLI["Gemini CLI"] -->|"personal plans moved to"| AntigravityCLI["Antigravity CLI"]
  Windsurf -->|"renamed 2026"| DevinDesktop["Devin Desktop"]
  Cursor -->|"renamed 2026"| GrokBuild["Grok Build"]
```

Edges are relationships the projects document. The sections below cite them.

## The next line

GitHub showed [Copilot as a technical preview on 2021-06-29](https://github.blog/news-insights/product-news/introducing-github-copilot-ai-pair-programmer/) and called it an “AI pair programmer”. It ran on [OpenAI’s Codex, a model trained on public code](https://openai.com/index/openai-codex/). Copilot became [generally available on 2022-06-21](https://github.blog/news-insights/product-news/github-copilot-is-generally-available-to-all-developers/).

What became easier: writing familiar code. What remained hard: for our bug report, knowing which line to be on.

## From suggestion to change

Paul Gauthier’s aider brought chat to a Git repository; [its earliest GitHub release](https://github.com/Aider-AI/aider/releases/tag/v0.5.0) is from June 2023. Two ideas lasted. It sends the model a [map of the repository](https://aider.chat/docs/repomap.html) so that it can find code it was not shown, and it [commits every change](https://aider.chat/docs/git.html), so any step can be undone.

What became easier: a request could touch several files. What remained hard: the developer was still the one who ran the tests and pasted the errors.

## The loop

An agent closes that gap. It gets tools for reading, editing and running commands, sees the results and continues until it believes the task is done.

```text
Completion:  you find the line → the model suggests → you run the tests
Agent:       you describe the bug → the model searches, edits and runs the tests, and repeats → you review
```

Cognition [introduced Devin on 2024-03-12](https://cognition.com/blog/introducing-devin) as an “AI software engineer” with its own shell, editor and browser. Agents then reached ordinary editors. Cline, [first released as Claude Dev in July 2024](https://github.com/cline/cline/releases/tag/v1.0.4), asked for approval before each file change and command. [Windsurf](https://devin.ai/blog/windsurf-launch) and [Cursor 0.43](https://cursor.com/changelog/0-43-x) followed that November, and [Copilot’s agent mode](https://code.visualstudio.com/blogs/2025/04/07/agentMode) reached all VS Code users in April 2025.

At the same time the editor became optional:

| Date       | Event                                                                                                                                               |
| ---------- | --------------------------------------------------------------------------------------------------------------------------------------------------- |
| 2025-01-28 | Block [open-sources goose](https://block.xyz/inside/block-open-source-introduces-codename-goose)                                                    |
| 2025-02-24 | Anthropic [previews Claude Code](https://www.anthropic.com/news/claude-3-7-sonnet), a terminal agent                                                |
| 2025-04-16 | OpenAI publishes [Codex CLI](https://registry.npmjs.org/@openai/codex), later [rewritten in Rust](https://github.com/openai/codex/discussions/1174) |
| 2025-05-14 | Earliest release of [OpenCode](https://github.com/anomalyco/opencode/releases/tag/v0.0.45), which works with many providers                         |
| 2025-06-25 | Google [open-sources Gemini CLI](https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemini-cli-open-source-ai-agent/)    |

A terminal agent works with every editor, over SSH and in CI, and it can use any command-line tool the developer already has. An older, separate project called OpenCode, written in Go, [was archived](https://github.com/opencode-ai/opencode) and continues as Charm’s [Crush](https://charm.land/blog/crush-comes-home/).

What became easier: the tool found the bug, fixed it and showed passing tests. What remained hard: trust. The agent acts with the developer’s own permissions, and constant approval questions train people to say yes.

## Work in the background

Giving the agent its own machine removes the questions. OpenAI’s [Codex in the cloud](https://openai.com/index/introducing-codex/), on 2025-05-16, runs each task in a separate sandbox. Three days later GitHub’s [coding agent](https://github.blog/news-insights/product-news/github-copilot-meet-the-new-coding-agent/) could be assigned an issue and answered with a draft pull request, using GitHub Actions as its computer. This is where the topic meets [CI/CD](../cicd/history.md) and [development environments](../deac/history.md): an agent needs the same reproducible setup as a new colleague.

Local agents got limits instead. Claude Code, for example, documents [a sandbox enforced by the operating system](https://code.claude.com/docs/en/sandboxing) for the commands it runs.

What became easier: several tasks at once. What remained hard: somebody still has to understand each change before it ships.

## Shared formats

Every agent first had its own instruction file and plug-in system. Those turned into common formats faster than in most categories:

- **Tools:** Anthropic [open-sourced the Model Context Protocol](https://www.anthropic.com/news/model-context-protocol) on 2024-11-25, so one server can offer a tool to every agent.
- **Instructions:** [AGENTS.md](https://agents.md/) is a plain Markdown file for agents, next to the README for people.
- **Procedures:** Anthropic introduced [Agent Skills](https://www.anthropic.com/research/equipping-agents-for-the-real-world-with-agent-skills) in October 2025 and published them as [an open standard](https://agentskills.io/home) that December.
- **Editors:** Zed’s [Agent Client Protocol](https://zed.dev/blog/bring-your-own-agent-to-zed) lets an editor host any agent, much as the Language Server Protocol did for language support.

On 2025-12-09 MCP, goose and AGENTS.md moved to the [Agentic AI Foundation](https://openai.com/index/agentic-ai-foundation/) under the Linux Foundation, with rivals among its founders.

```markdown
<!-- AGENTS.md: read by many agents, useful to people too -->
- Run `pnpm test` before you finish.
- Prices are integers in cents. Never use floating-point numbers for them.
```

## Owners and names

The tools changed hands as quickly as they appeared:

| Date       | Event                                                                                                                                                             |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 2025-07-14 | Cognition [agrees to acquire Windsurf](https://cognition.com/blog/windsurf)                                                                                       |
| 2026-05-15 | [Roo Code](https://github.com/RooCodeInc/Roo-Code) shuts down                                                                                                     |
| 2026-06-02 | Windsurf is [renamed Devin Desktop](https://devin.ai/blog/windsurf-is-now-devin-desktop)                                                                          |
| 2026-06-18 | Google [moves Gemini CLI’s personal plans to Antigravity CLI](https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/) |
| 2026-08-14 | [SpaceX completes its acquisition of Cursor](https://cursor.com/blog/joining-spacex)                                                                              |
| 2026-11-30 | Cursor is [renamed Grok Build](https://grok.com/news/cursor-is-now-grok-build)                                                                                    |
| 2026-12-21 | OpenHands announces that it is [joining micro1](https://www.openhands.dev/blog/openhands-is-joining-micro1)                                                       |

The agent companies also bought the tools their agents use. The [package manager history](../packages/history.md#who-runs-the-registry-and-who-can-publish) covers Bun and Astral.

What became easier: starting. What remains hard: deciding what deserves to be built, and reading the result carefully enough to be responsible for it. The parts most likely to outlast any one agent are your tests, your written conventions and the shared formats that hold them.
