# Project Navigation

Last updated:

Use this file as the routing layer for a large project. It is not the full project state and should not duplicate reports.

## Entry Points

For normal tasks, start with the smallest current context:

1. `memory/MEMORY_INDEX.md`, `memory/STATE.md`, and `memory/TASKS.md` if a memory layer exists.
2. `management/PROJECT_TREE.md` or `PROJECT_TREE.md`.
3. `management/PROJECT_STATUS.md` or `PROJECT_STATUS.md`.
4. The current row in `management/TASK_BOARD.md` or `TASK_BOARD.md`.

Only expand after the current branch, owner, blocker, or evidence path is identified.

## Management Layer

Management files route work and record durable project control state:

| File | Purpose |
| --- | --- |
| `PROJECT_CONFIG.md` | Project policy, mode, privacy, token, sync, and authority rules |
| `PROJECT_TREE.md` | Scientific and operational control tree |
| `PROJECT_STATUS.md` | Current project-level phase, milestone, blockers, and next actions |
| `TASK_BOARD.md` | Current operational board and task gates |
| `AGENT_REGISTRY.md` | Role boundaries, Codex task IDs, ownership, and lifecycle |
| `ROADMAP.md` | Milestones and timeline |

## Memory Layer

When present, memory files store durable project knowledge:

| File | Purpose |
| --- | --- |
| `MEMORY_INDEX.md` | Pointers to memory entries |
| `STATE.md` | Current truth, current focus, active blockers, and next actions |
| `TASKS.md` | Current task truth and ownership |
| `DECISIONS.md` | Stable decisions and rationale |
| `EXPERIMENTS.md` | Experiment outcomes and reusable conclusions |
| `ENVIRONMENT.md` | Environment, server, command, and path rules |
| `KNOWLEDGE.md` | Reusable project-specific lessons and known pitfalls |
| `SESSION_LOG.md` | Lightweight session notes only; not a primary fact source |

Do not duplicate long information across management and memory. Store routing and lifecycle in management; store reusable truth in memory.

## Current Override Rule

For long projects, `STATE.md` and `TASKS.md` may contain a top `Current Override` or `Current Board` section.

- Treat that top section as the current operational truth.
- Treat older active/blocked rows below it as historical unless explicitly reactivated.
- Do not let old `ACTIVE`, `WAITING`, or `BLOCKED` labels override the current board.

## Controller Drift Repair

If this navigation file, the project bootstrap, `PROJECT_CONFIG.md`,
`PROJECT_STATUS.md`, `TASK_BOARD.md`, `PROJECT_TREE.md`, or memory current
sections disagree:

1. Use the newest explicit user instruction and newest top current guard.
2. Patch the smallest stale entry points before delegating more work.
3. Mark older conflicting boards as historical unless explicitly reactivated.
4. Record the repair as a concise report and reusable lesson.
5. Do not interrupt active specialist tasks for non-urgent sync.

## Durable State Updates

When durable state changes, update the minimum correct records:

| Change | Memory Update | Management Update |
| --- | --- | --- |
| Training launched/completed/failed/stopped | `STATE.md`, `TASKS.md`, `EXPERIMENTS.md` | `TASK_BOARD.md`, relevant `PROJECT_STATUS.md` or `PROJECT_TREE.md` branch |
| Evaluation PASS/FAIL/verdict | `STATE.md`, `TASKS.md`, `EXPERIMENTS.md` | `TASK_BOARD.md`, relevant tree/results branch |
| Owner reassignment or thread takeover | `TASKS.md` | `AGENT_REGISTRY.md`, `TASK_BOARD.md`, management branch |
| Blocker appeared/resolved | `STATE.md`, `TASKS.md` | `TASK_BOARD.md`, status/tree branch if project-level |
| New method/checkpoint/claim decision | `DECISIONS.md`, `STATE.md` | `PROJECT_TREE.md`, `PROJECT_STATUS.md`, roadmap if needed |
| Reusable correction or operating rule | `KNOWLEDGE.md` | `LESSONS_LEARNED.md` or `PROJECT_CONFIG.md` when it affects management rules |

Routine no-change heartbeats should not update multiple files.

## Role Routing

| Task Type | Typical Owner | First Extra Context |
| --- | --- | --- |
| Project control or thread routing | Project Manager | `AGENT_REGISTRY.md` |
| Architecture or experiment design | Research/Architecture lead | `DECISIONS.md` or the current design report |
| Model or tensor dataflow | Model Engineer | target code/config and one handoff report |
| Training launch or monitor | Training Engineer | current config/run report and relevant environment rule |
| Evaluation or checkpoint verdict | Evaluation Scientist | run-local eval artifact and `EXPERIMENTS.md` |
| Manuscript or figures | Publication Lead | accepted evidence and paper plan |

## Broad Scan Triggers

Use broad scans only for project restructuring, contradictory evidence, stale control files, changed scientific claims, unclear ownership, or missing current-board state.
