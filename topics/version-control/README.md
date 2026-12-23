# Version control and forges — tool selection

[All categories](../../README.md) · [History](history.md)

A version control system records changes; a forge hosts repositories and adds review, issues and automation. They are separate choices, so there are two tables. Each has one row per tool, in ascending order of the earliest verified public milestone. The date links to its source. Generations are editorial and overlap; the [history](history.md#generations) explains them. Status was checked in December 2026.

## Version control systems

| Date                                                                                             | Tool         | Milestone                                                                   | Generation               | Choose when                                                             |
| ------------------------------------------------------------------------------------------------ | ------------ | --------------------------------------------------------------------------- | ------------------------ | ----------------------------------------------------------------------- |
| [Early 1970s](https://book.mercurial-scm.org/read/intro.html)                                    | SCCS         | Written by Marc Rochkind at Bell Labs                                       | G1 · Single files        | Historical                                                              |
| [Early 1980s](https://book.mercurial-scm.org/read/intro.html)                                    | RCS          | Written by Walter Tichy                                                     | G1 · Single files        | Historical, except for tracking a lone file on one machine              |
| [1986-07](https://www.gnu.org/software/trans-coord/manual/cvs/cvs.html)                          | CVS          | Shell scripts posted by Dick Grune                                          | G2 · Central server      | Historical                                                              |
| [2004-02-23](https://subversion.apache.org/docs/release-notes/release-history.html)              | Subversion   | 1.0.0                                                                       | G2 · Central server      | Keeping large binary files in one central, access-controlled repository |
| [2005-04-07](https://github.com/git/git/commit/e83c5163316f89bfbde7d9ab23ca2e25604af290)         | Git          | First commit; [1.0.0 on 2005-12-21](https://github.com/git/git/tree/v1.0.0) | G3 · Distributed         | Almost every new project                                                |
| [2005](https://book.mercurial-scm.org/read/intro.html)                                           | Mercurial    | Started, weeks apart from Git                                               | G3 · Distributed         | Working on a project that already uses it                               |
| [2022-03-13](https://github.com/jj-vcs/jj/releases/tag/v0.3.0)                                   | Jujutsu (jj) | 0.3.0, earliest GitHub release                                              | G4 · New clients for Git | Reworking stacks of commits often, in an ordinary Git repository        |
| [2022-11-15](https://engineering.fb.com/2022/11/15/open-source/sapling-source-control-scalable/) | Sapling      | Client open-sourced by Meta                                                 | G4 · New clients for Git | Wanting Meta’s stacked workflow with GitHub                             |

## Forges

| Date                                                                | Tool    | Milestone                                                                            | Generation                   | Choose when                                                               |
| ------------------------------------------------------------------- | ------- | ------------------------------------------------------------------------------------ | ---------------------------- | ------------------------------------------------------------------------- |
| [2008-04-10](https://github.blog/news-insights/we-launched/)        | GitHub  | Public launch                                                                        | Hosted forge                 | Wanting the largest community and the most integrations                   |
| [2011-10](https://handbook.gitlab.com/handbook/company/history/)    | GitLab  | First commit by Dmitriy Zaporozhets                                                  | Hosted or self-managed forge | Wanting code, CI/CD and security in one product you can also run yourself |
| [2014-03-31](https://github.com/gogs/gogs/releases/tag/v0.2.0)      | Gogs    | 0.2.0, earliest GitHub release                                                       | Self-hosted forge            | Keeping an existing installation. Compare Gitea and Forgejo               |
| [2016-12-24](https://github.com/go-gitea/gitea/releases/tag/v1.0.0) | Gitea   | 1.0.0; [fork of Gogs announced 2016-12-08](https://blog.gitea.com/welcome-to-gitea/) | Self-hosted forge            | Running a small forge, with a company offering support and hosting        |
| [2022-12-15](https://forgejo.org/2022-12-15-hello-forgejo/)         | Forgejo | Launched as a fork of Gitea                                                          | Self-hosted forge            | Running a small forge that a non-profit governs                           |

## Notes for choosing

- Use Git unless something forces another choice. jj and Sapling both work on Git repositories, so trying them does not commit the rest of the team.
- jj still calls itself [experimental](https://github.com/jj-vcs/jj), while stating that its Git compatibility is stable.
- Prepare for Git 3.0. It will [create new repositories with SHA-256 and reftable, and need Rust to build](https://git-scm.com/docs/BreakingChanges). No release date is set; tools that read `.git` directly or assume 40-character hashes are the ones to test.
- Issues, reviews and automation do not move with a repository as easily as its commits. Weigh them more than the price when choosing a forge.
- Large changes are easier to review as a stack of small ones. GitHub documents [stacked pull requests](https://docs.github.com/en/pull-requests/how-tos/stacked-pull-requests) through its `gh stack` extension, and jj and Sapling make editing the stack simple.
- Bitbucket [removed its Mercurial repositories in 2020](https://www.atlassian.com/blog/bitbucket/sunsetting-mercurial-support-in-bitbucket).
