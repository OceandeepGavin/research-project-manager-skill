# Task Board

Last updated:

## Current Board Override

Use this section for long projects with many historical task rows. Read this section first.

Older rows below are retained as history and must not override this current board unless explicitly reactivated.

| ID | Current Focus | Owner/Role | Current State | Acceptance Criteria | Next |
| --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |

## Durable State Update Rule

Update this board only when durable task state changes: launched, completed, failed, blocked, unblocked, owner changed, QA PASS/FAIL, training authorized/stopped, evaluation verdict, or accepted decision. Transient evidence belongs in reports or run-local artifacts.

If using `research-agent-memory`, also update `memory/TASKS.md` for current task truth and `memory/STATE.md` when the project focus/blocker changes.

## Active

| ID | Task | Owner/Role | Thread ID | State/Gate | Files | Due/Target | Acceptance Criteria | Report |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T001 |  |  |  | ASSIGNED |  |  |  |  |

## Engineering Delivery Gates

Use for model, trainer, config, checkpoint, metric, export, debug, server, or experiment-enabling work.

Allowed states:

`ASSIGNED -> IMPLEMENTING -> ENG_HANDOFF_CANDIDATE -> QA_PASS -> INTEGRATION_READY -> SERVER_SMOKE_PASS -> EXPERIMENT_ENABLED`

| Task ID | Current Gate | Gate Owner | QA Status | Formal Config Checked | Producer-To-Consumer Trace | Server Smoke | Experiment Enabled | Evidence Path | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | ASSIGNED |  | Not started | No | No | No | No |  |  |

## Codex Task Operations

| Operation ID | Thread ID | Operation | Status Before | Status After | Safe To Interrupt? | Notes |
| --- | --- | --- | --- | --- | --- | --- |
|  |  | rename / pin / sync / archive / handoff / recover |  |  | No |  |

## Parallel Work

| Plan | Package ID | Role | Owner | Thread ID | Worktree/Branch | Status | Report | Integration Owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  |

## Queued

| ID | Task | Owner/Role | Dependency | Priority | Blocking Fix Or Enhancement | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| T002 |  |  |  |  |  |  |

## Blocked

| ID | Task | Blocker | Needed To Unblock | Owner |
| --- | --- | --- | --- | --- |
|  |  |  |  |  |

## Completed

| ID | Task | Thread ID | Completed On | Report | Follow-up | Archive Status |
| --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |
