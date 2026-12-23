# Version control and forges — history

[All categories](../../README.md) · [Choose a tool](README.md)

Follow one change made by two people at the same time. Each edits the same file; both versions must survive, and somebody has to join them. The first tools prevented the situation with a lock. Later ones expected it, then moved it to a website, and the newest treat even a conflict as something you can save.

## Generations

Generations are editorial, overlap, and do not imply that later tools replaced earlier ones.

| Generation               | Representative tools           | What changed                                               | What stayed hard                                                    |
| ------------------------ | ------------------------------ | ---------------------------------------------------------- | ------------------------------------------------------------------- |
| G1 · Single files        | SCCS, RCS                      | Every version of a file is kept                            | One machine, and no idea of a project-wide change                   |
| G2 · Central server      | CVS, Subversion                | A team shares one repository and works in parallel         | The server is needed for history, and branches are awkward to merge |
| G3 · Distributed         | Git, Mercurial                 | Everybody has the full history and can commit offline      | A steep interface, and no standard way to review                    |
| Parallel · Forges        | GitHub, GitLab, Gitea, Forgejo | Review, issues and automation gather around the repository | Everything except the commits belongs to the forge                  |
| G4 · New clients for Git | Sapling, Jujutsu               | The interface changes while the storage stays compatible   | The forge still thinks in branches                                  |

```mermaid
flowchart LR
  SCCS -->|"free alternative"| RCS
  CVS -->|"replacement for"| Subversion
  BitKeeper -->|"free licence withdrawn, 2005"| Git
  Mercurial -->|"extended by Meta into"| Sapling
  Mercurial -->|"ideas used by"| Jujutsu
  Git -->|"storage used by"| Jujutsu
  Git -->|"storage supported by"| Sapling
  Gogs -->|"forked 2016"| Gitea
  Gitea -->|"forked 2022"| Forgejo
```

Edges are relationships the projects document. The sections below cite them.

## From files to a shared server

The Mercurial project’s own book [begins the story with SCCS](https://book.mercurial-scm.org/read/intro.html), written by Marc Rochkind at Bell Labs in the early 1970s. Walter Tichy’s RCS was a free alternative in the early 1980s. Both tracked single files on one machine.

CVS began as [shell scripts that Dick Grune posted in July 1986](https://www.gnu.org/software/trans-coord/manual/cvs/cvs.html); Brian Berliner rewrote it in April 1989. It let people edit the same file and merge afterwards. By 2000 its limits were clear. CollabNet [looked for developers to write a replacement](https://svnbook.red-bean.com/en/1.7/svn.intro.whatis.html), and [Subversion 1.0.0](https://subversion.apache.org/docs/release-notes/release-history.html) followed on 2004-02-23.

What became easier: a commit described a change to the whole project. What remained hard: looking at history or committing needed the server, and only those with access could commit at all.

## Everybody has the history

Linux kernel development used BitKeeper, a proprietary distributed system. In 2005 the relationship with its company broke down and [the free licence was withdrawn](https://git-scm.com/book/en/v2/Getting-Started-A-Short-History-of-Git). Linus Torvalds wrote a replacement; [the first commit](https://github.com/git/git/commit/e83c5163316f89bfbde7d9ab23ca2e25604af290) is dated 2005-04-07 and calls it “the information manager from hell”. The goals were speed, a simple design and thousands of parallel branches. [Mercurial](https://book.mercurial-scm.org/read/intro.html) began in the same year with similar aims and a gentler interface.

```bash
# Subversion: every step talks to the server
svn copy ^/trunk ^/branches/totals -m "Start work" && svn switch ^/branches/totals
svn commit -m "Fix total"
```

```bash
# Git: branch and commit locally, then share when ready
git switch -c totals
git commit -am "Fix total" && git push -u origin totals
```

What became easier: branches cost nothing, and anybody could contribute from a full copy. What remained hard: finding the copy, and discussing the change.

## The forge

GitHub added [pull requests on 2008-02-23](https://github.blog/news-insights/the-library/oh-yeah-there-s-pull-requests-now/), before its [public launch on 2008-04-10](https://github.blog/news-insights/we-launched/). At first a pull request was only a message. In August 2010 it became [“living discussions about the code you want merged”](https://github.blog/news-insights/pull-requests-2-0/), which made review part of the repository’s home.

GitLab [started in October 2011](https://handbook.gitlab.com/handbook/company/history/) because Dmitriy Zaporozhets wanted a good collaboration tool for his team, and its CI followed a year later. [The CI/CD history](../cicd/history.md) continues from there.

The forge also decided which system won. Bitbucket [supported only Mercurial at first](https://www.atlassian.com/blog/bitbucket/sunsetting-mercurial-support-in-bitbucket). When it ended that support in 2020, it cited a survey in which almost 90% of developers used Git and about 3% Mercurial.

### Who owns it

| Date       | Event                                                                                                                                                                         |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 2016-12-08 | Contributors who found the single-maintainer model of Gogs frustrating [present Gitea](https://blog.gitea.com/welcome-to-gitea/)                                              |
| 2018-06-04 | Microsoft [announces that it will acquire GitHub](https://news.microsoft.com/source/2018/06/04/microsoft-to-acquire-github-for-7-5-billion/) for $7.5 billion                 |
| 2022-10-30 | Gitea’s lead explains that [domains and trademark moved to a new company, Gitea Ltd.](https://blog.gitea.com/a-message-from-lunny-on-gitea-ltd.-and-the-gitea-project/)       |
| 2022-12-15 | [Forgejo launches](https://forgejo.org/2022-12-15-hello-forgejo/) in response, under the non-profit Codeberg e.V.                                                             |
| 2024-02-15 | Forgejo [becomes a hard fork](https://forgejo.org/2024-02-forking-forward/), and later [adopts a copyleft licence](https://forgejo.org/2024-08-gpl/)                          |
| 2025-08-11 | GitHub’s chief executive [announces their departure](https://github.blog/news-insights/company-news/goodbye-github/); GitHub continues inside Microsoft’s CoreAI organisation |

Gogs, Gitea and Forgejo show one pattern twice: people forked the code because they disagreed about who should decide, not about what it did.

## New clients, same storage

Meta’s monorepo outgrew public tools. Its answer started as [an extension to Mercurial](https://engineering.fb.com/2022/11/15/open-source/sapling-source-control-scalable/) and became Sapling after ten years; the client was open-sourced on 2022-11-15 with Git support.

Martin von Zweigbergk [started Jujutsu as a hobby project in late 2019](https://github.com/jj-vcs/jj), and it became a full-time project at Google. It stores commits in a Git repository but changes the model. The working copy is itself a commit, so there is no staging area. Editing an old commit rebases everything after it. A conflict can be committed and resolved later, and every operation can be undone.

```bash
# Git: change an earlier commit in a stack
git commit --fixup=<commit> && git rebase -i --autosquash main
```

```bash
# jj: edit it, and the later commits follow
jj edit <change>
```

Stacks reached the forge too: GitHub now documents [stacked pull requests](https://docs.github.com/en/pull-requests/how-tos/stacked-pull-requests).

Git itself is preparing its first incompatible release in years. Version 2.98 on 2026-12-21 [skipped more than forty numbers on purpose](https://github.blog/open-source/git/highlights-from-git-2-98/) to signal that 3.0 is near. [The planned changes](https://git-scm.com/docs/BreakingChanges) include SHA-256 for new repositories, a new storage format for references and a mandatory Rust toolchain.

What became easier: rewriting your own unfinished work without fear. What remains hard: the discussion, the approvals and the automation still live in one company’s database, while the commits can go anywhere.
