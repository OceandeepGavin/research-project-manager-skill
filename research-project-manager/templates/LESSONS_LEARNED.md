# Lessons Learned

Last updated:

Purpose: capture corrections and reusable operational rules so future agents do not repeat known mistakes.

Use this file narrowly. Search relevant categories before risky or repeat-prone work; do not read the whole file for every task.

## Active Lessons

| ID | Category | Trigger / When To Check | Wrong Pattern To Avoid | Correct Pattern | Evidence / Source | Owner | Status | Review Date |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L001 | server / windows / git / code / config / qa / release |  |  |  |  |  | active |  |

## Category Index

Use these keywords for targeted lookup.

| Category | Search Terms | Typical Use |
| --- | --- | --- |
| server | server, ssh, gpu, remote, checkpoint, rsync, train | Before server smoke, deployment, sync, or training launch |
| windows | windows, powershell, path, conda, env, shell | Before local Windows commands or environment setup |
| git | git, branch, worktree, dirty, commit, push, proxy | Before Git operations, worktree split, or release |
| code | bug, module, tensor, dataflow, config, import, test | Before touching known fragile code paths |
| qa | QA, PARTIAL, FAIL, gate, producer-to-consumer | Before handoff, acceptance, or repeated QA failure |
| release | public, privacy, version, tag, sensitive, path | Before beta/public publication |

## Recent Corrections

| Date | Task ID / Thread | Correction Summary | Lesson ID | Applied To Future Work? |
| --- | --- | --- | --- | --- |
|  |  |  |  |  |

## Stale Or Superseded Lessons

| ID | Superseded By | Reason | Date |
| --- | --- | --- | --- |
|  |  |  |  |

## Privacy Rules

- Do not store passwords, tokens, private server addresses, patient identifiers, or sensitive raw data.
- Prefer generic command patterns and placeholders over secrets.
- Link to reports or project docs for evidence instead of copying long logs.
