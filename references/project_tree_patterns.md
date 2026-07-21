# Project Tree Patterns

Use this reference when creating or revising `PROJECT_TREE.md`.

## Principle

`PROJECT_TREE.md` is a control map, not a full archive. Keep it compact and update only branches that changed.

For normal specialized tasks, do not scan the full project. Use:

1. `PROJECT_TREE.md`
2. `PROJECT_STATUS.md`
3. the relevant task row in `TASK_BOARD.md`
4. one relevant topical document, code area, or report

Before doing any broad scan, check whether the tree already answers:

- current goal
- current milestone
- active workstreams
- blockers
- evidence gaps
- publication story
- next actions

If it does, summarize from the tree and avoid rediscovering the whole project.

Broad scanning is justified only for total project integration, project restructuring, conclusion changes, evidence conflicts, contradictory project files, or an unusably stale/missing tree.

## Node Status Tags

Use short status tags when useful:

- `[unknown]` - not established yet
- `[active]` - currently being worked on
- `[blocked]` - blocked by a missing input, decision, result, or dependency
- `[done]` - completed and documented
- `[stale]` - may be outdated and needs review
- `[risk]` - important uncertainty or validity threat

## Update Rules

Prefer incremental updates:

1. Identify the branch affected by the current task.
2. Update only that branch.
3. Add one row to `Changed Branches`.
4. Mark stale nodes rather than rewriting uncertain content.
5. Avoid copying full reports into the tree; link to the relevant file or report path.

Do a full tree refresh only when:

- the user asks for a full project restructuring
- the main claim or research goal changes
- project files strongly contradict each other
- evidence conflicts require reconciliation
- the tree is missing or too stale to guide work

## Common Branches

AI paper projects usually need:

- Research Goal
- Knowledge Base / Literature
- Knowledge Base / Data
- Knowledge Base / Methods
- Execution / Engineering
- Execution / Experiments
- Execution / Results
- Publication
- Management

Writing-only projects may emphasize:

- Research Goal
- Knowledge Base / Literature
- Publication
- Management

Benchmark projects may emphasize:

- Research Goal
- Knowledge Base / Data
- Knowledge Base / Methods / Baselines
- Execution / Experiments
- Execution / Results
- Management
