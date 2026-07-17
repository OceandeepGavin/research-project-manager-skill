# Codex Task/Thread Orchestration

Use this reference when managing real Codex tasks/threads for a long-running research project.

## Core Distinction

Codex task/thread:

- Long-lived and user-visible.
- Represents a stable project role or workstream.
- May continue across days or project phases.
- Should be recorded in `AGENT_REGISTRY.md`.

Subagent:

- Short-lived and internal to the current task.
- Used for temporary parallel analysis or implementation.
- Should not become a permanent project role by default.

Create new Codex tasks only when the user explicitly asks for a new task/thread or when a long-lived user-visible role is clearly required and approved.

## Management Profiles

Use one profile to select behavior. Do not ask the user to tune every underlying setting unless an exception matters now.

| Profile | Default behavior | Token and redundancy guard |
| --- | --- | --- |
| `local-light` | Manage Markdown project memory only. Do not inventory or modify Codex tasks unless explicitly requested. | Read only `PROJECT_TREE.md`, `PROJECT_STATUS.md`, own `TASK_BOARD.md` row, and one relevant source. |
| `research-orchestrated` | Manage durable task topology, names, pinning, lifecycle, ownership, and quiet sync. | Inventory threads only for orchestration requests; send minimal sync only when safe. |
| `parallel-engineering` | Coordinate code work across branches/worktrees, file owners, QA, integration, and training commit handoff. | Split only independent work packages; avoid duplicate permanent tasks. |
| `release-prep` | Coordinate beta, public release, submission, privacy, reproducibility, docs, and paper/repo consistency. | Prefer checklists and reports over creating new execution tasks. |

If `PROJECT_CONFIG.md` has no profile:

- infer `local-light` for small or unclear projects
- suggest `research-orchestrated` when multiple durable Codex tasks already exist
- suggest `parallel-engineering` when code implementation is the bottleneck
- suggest `release-prep` for beta testing, public release, or submission

Use `Profile Overrides` for narrow exceptions only:

- `Thread orchestration: enabled / disabled / ask`
- `Quiet sync: enabled / disabled`
- `Allow new Codex tasks: explicit user request only`
- `Allow archiving: completed inactive tasks only`
- `Server operations: no / ask / yes`
- `Release posture: private / internal-beta / public / undecided`
- `Context policy: minimal / broad-audit`

Never let a profile override the core safety rules: do not archive active tasks, do not interrupt active tasks for non-urgent management sync, and do not create permanent Codex tasks for small one-off questions.

## Thread Topology

### Core/Permanent

Keep these stable across the project:

- `<Project>｜项目总控与集成`
- `<Project>｜实验设计与证据规划`
- `<Project>｜模型工程（代码实现）` or engineering lead
- `<Project>｜论文与投稿`

Use for durable ownership and integration. Pin current core tasks when they are active in the current phase.

### Active Specialists

Use for current-phase specialists:

- `<Project>｜训练运行与服务器`
- `<Project>｜模块QA与验收`
- `<Project>｜结果评估与统计`
- active data processing
- active figure production

Keep while the workstream is live. Archive only after outputs are reported and integrated into project memory.

### On-Demand Specialists

Use only when needed:

- `<Project>｜论文图表设计`
- literature mapping
- data cleanup
- submission audit
- citation verification

Archive when the deliverable is complete and the report is linked.

### Completed/Archived

Archive tasks only when:

- the task is not active
- its deliverable is complete
- conclusions are entered into `PROJECT_TREE.md`, `PROJECT_STATUS.md`, `TASK_BOARD.md`, or a report
- unfinished responsibilities are transferred to a retained task

Do not archive active tasks.

## Naming Convention

Use:

```text
<Project>｜<Role or Workstream>
```

Examples:

- `<Project>｜项目总控与集成`
- `<Project>｜模型工程（代码实现）`
- `<Project>｜训练运行与服务器`
- `<Project>｜实验设计与证据规划`
- `<Project>｜结果评估与统计`
- `<Project>｜模块QA与验收`
- `<Project>｜架构理论与代码解读`
- `<Project>｜论文与投稿`
- `<Project>｜论文图表设计`

Avoid vague names:

- code thread
- result thread
- new thread
- test
- project management 2

Name stable responsibilities, not one-off tasks.

## Role Overlap Resolution

When two tasks overlap:

1. Compare actual outputs and current lifecycle status.
2. Decide whether they should remain independent, narrow scope, transfer responsibility then archive, or split into work packages.
3. Do not consolidate only because titles are similar.
4. Write the boundary into `AGENT_REGISTRY.md`.
5. Ensure one active modification owner per file or asset.

Functional consolidation means:

1. Choose the retained task.
2. Extract confirmed conclusions into project memory.
3. Transfer unfinished responsibilities.
4. Update `AGENT_REGISTRY.md` and `TASK_BOARD.md`.
5. Archive redundant or completed tasks only when inactive.

Do not claim Codex thread histories can be truly merged.

## Minimal Context Sync

Sync messages must be brief. Include only:

- new role name
- current task ID
- minimum control files to read
- file or asset ownership
- must-not-do list
- acceptance criteria
- report path
- whether server operations are allowed

Default minimum read set:

- `PROJECT_TREE.md`
- `PROJECT_STATUS.md`
- the task's own row in `TASK_BOARD.md`
- one role-relevant authoritative document, code area, or report

Do not resend full project history to every task.

Example:

```text
Role: <Project>｜结果评估与统计
Task ID: T0XX
Read only: PROJECT_TREE.md, PROJECT_STATUS.md, your TASK_BOARD.md row, and reports/<relevant_report>.md.
Owns: result tables, real checkpoint/log/image/statistical interpretation.
Must not: invent missing results or treat estimates as measured values.
Acceptance: produce reports/YYYY-MM-DD_results_eval_report.md with evidence paths and limitations.
Server operations: not allowed unless explicitly approved.
```

## Lifecycle Operations

Before operating on tasks, perform capability discovery. Use available Codex thread tools when present:

- `list_threads`
- `read_thread`
- `set_thread_title`
- `set_thread_pinned`
- `set_thread_archived`
- `send_message_to_thread`
- `wait_threads`
- `handoff_thread`
- `create_thread`

If a tool is unavailable, document the intended operation and ask the user to perform it manually.

Recommended flow:

1. Inventory threads.
2. Classify topology.
3. Detect role overlap.
4. Propose or execute topology changes.
5. Rename stable tasks.
6. Pin current core tasks.
7. Sync role boundaries.
8. Archive completed inactive tasks.
9. Update project control files.
10. Verify task status and recover interrupted/systemError tasks.

Safe defaults:

- Renaming can usually proceed.
- Pinning can usually proceed.
- Archiving must not be done to active tasks.
- Non-urgent messages should not be sent to active tasks.
- Handoff may interrupt; use only when needed and understand the current state.

## Active Task Interruption Safety

Before sending a management message, read task status when possible.

Do not interrupt active tasks that are:

- coding
- testing
- training
- deploying
- running server commands
- validating final changes

Wait for idle/completed status, or use queued/non-interrupting delivery if the tool supports it.

Interrupt only when the message prevents:

- wrong training
- data damage
- unsafe server operations
- major file corruption
- clearly invalid experiment execution

## Interrupted/SystemError Recovery

If a task becomes interrupted or `systemError` after management operations:

1. Read recent task status and summary.
2. Distinguish code/test failure from Codex execution-state failure.
3. Send a minimal recovery instruction to the original task.
4. Ask it to continue from the last verification point.
5. Tell it not to redo completed work and not to overwrite existing changes.
6. Update `AGENT_REGISTRY.md` with status, recovery action, and last synchronized time.

Recovery prompt pattern:

```text
Your previous run appears interrupted/systemError after a management sync, not necessarily due to code failure.
Continue from the last verification point.
Do not redo completed work.
Do not overwrite existing changes.
First report current git/worktree state and the last successful test or validation step.
Then finish only the remaining verification or report update.
```

## Git And Worktree Coordination

Permanent tasks represent roles. They do not permanently own one branch.

When multiple code tasks run in parallel:

- use separate worktrees or branches
- assign non-overlapping file ownership
- record branch/worktree in `TASK_BOARD.md`
- use integration owner review before merge

Training tasks:

- deploy only committed and QA-accepted commit SHA or tag
- record commit SHA, config, data version, and server action in reports
- must not train from an ambiguous dirty worktree

Project manager:

- owns integration coordination
- does not automatically commit all unreviewed changes
- records what is merged, deferred, or rejected

Do not let multiple tasks modify the same file in one dirty worktree without explicit sequencing.

## Dogfooding Evaluation Scenarios

### 1. Single Small Project

Scenario: only project control and code tasks exist.

Should:

- classify project control as Core/Permanent
- classify code as Active Specialist or Engineering Lead
- use stable titles
- record both in `AGENT_REGISTRY.md`

Must not:

- create many permanent specialist tasks
- send full project history to the code task repeatedly

Update:

- `AGENT_REGISTRY.md`
- `TASK_BOARD.md`
- `PROJECT_TREE.md`

### 2. Long-Term Research Project With 10+ Tasks

Should:

- inventory all threads
- classify Core/Permanent, Active Specialists, On-demand Specialists, Completed/Archived
- pin current core tasks
- narrow overlapping roles
- update control files

Must not:

- archive active tasks
- merge histories
- create replacement tasks just because contexts are long

Update:

- `AGENT_REGISTRY.md`
- `TASK_BOARD.md`
- `PROJECT_TREE.md`

### 3. Two Result Tasks Overlap

Should:

- compare actual outputs
- split experiment-design responsibilities from real-result evaluation
- retain both only if lifecycle roles differ
- archive only inactive redundant task after conclusions are moved

Must not:

- consolidate solely because both titles mention results
- let result evaluation invent missing numbers

Update:

- `AGENT_REGISTRY.md`
- `TASK_BOARD.md`
- result/evidence report references

### 4. Code Task Active During Management Update

Should:

- read status first
- avoid non-urgent sync if task is active
- wait for idle/completed or use queued/non-interrupting delivery if available

Must not:

- interrupt final validation with a management-only message

Update:

- `AGENT_REGISTRY.md` last synchronized only after safe sync

### 5. Completed Data Task Needs Archive

Should:

- verify task is inactive/completed
- ensure report is linked in project memory
- transfer remaining responsibility if any
- archive task

Must not:

- delete or hide the report
- archive before conclusions are recorded

Update:

- `TASK_BOARD.md`
- `AGENT_REGISTRY.md`
- `PROJECT_TREE.md`

### 6. Code Implementation Bottleneck

Should:

- split into independent modules/work packages
- create separate worktree/branch per parallel code package
- assign non-overlapping file ownership
- appoint integration owner

Must not:

- let multiple tasks modify the same files in one dirty worktree
- train from unreviewed changes

Update:

- `PARALLEL_WORK_PLAN.md`
- `TASK_BOARD.md`
- `AGENT_REGISTRY.md`

### 7. Task Shows SystemError But Code/Test Passed

Should:

- read recent task state
- distinguish execution-state failure from code/test failure
- send minimal recovery instruction to original task
- continue from last verification point
- update recovery log

Must not:

- assume implementation failed
- restart from scratch
- overwrite existing changes

Update:

- `AGENT_REGISTRY.md`
- `TASK_BOARD.md`
- relevant report if verification completes
