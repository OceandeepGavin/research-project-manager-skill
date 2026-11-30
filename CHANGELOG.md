# Changelog

## 0.2.0 - 2026-11-30

- Narrow the skill description to research project control and continued execution.
- Add a concise startup path for existing projects, including current state and relevant task records.
- Add an incoming-handoff procedure that verifies evidence, resolves the next owner, and records actual dispatch or a pending condition.
- Align delegated task memory updates with source task IDs, artifact identities, and confirmed handoff status.

## 0.1.1 - 2026-08-31

Controller drift repair patch.

- Add Controller Drift Repair Protocol for long-running projects whose
  navigation, bootstrap, config, task board, or project tree revives stale plans
  despite newer current guards.
- Require PM to stop new delegation, identify the newest explicit instruction
  and top current guard, patch only the smallest stale entry points, and mark
  older conflicting boards as historical unless reactivated.
- Add the same guard to `templates/PROJECT_NAVIGATION.md`.
- Add eval coverage for stale-control conflict repair.
- Preserve non-interrupting sync: active specialist tasks should not be woken
  for non-urgent controller repair messages.

## 0.1.0 - 2026-08-12

First stable public release.

- Add layered `management/` plus `memory/` coordination guidance for projects that also use `research-agent-memory`.
- Add `PROJECT_NAVIGATION.md` as a low-cost routing entry point for large layered projects.
- Add Current Override / Current Board precedence rules so stale historical rows do not override current truth.
- Add durable-state mapping between memory files and management files.
- Add anti-stall execution guidance for fast visual pilots versus formal long runs.
- Update initialization support for management directories and navigation files.
- Add eval coverage for layered startup order, current-board precedence, formal training verdict sync, durable reports, and management-directory initialization.

## 0.1.0-beta.8 - 2026-07-22

Fix Skills CLI install compatibility.

- Convert `SKILL.md` frontmatter description to a folded YAML block so `npx skills add` can discover the root skill.
- Update README install instructions to use `npx skills add OceandeepGavin/research-project-manager-skill -g -y`.
- Align `VERSION` with the latest beta release line.

## 0.1.0-beta.7 - 2026-07-21

adjust git storage for better installation

## 0.1.0-beta.6 - 2026-07-21

Fit `research-agent-memory` skill

## 0.1.0-beta.5 - 2026-07-17

Add Compressed Collaboration / Low Token Mode.

- Add `compressed_collaboration.md` for compact routine updates, state-change-only sync, and durable-only management file updates.
- Add low-token project configuration fields for `token_policy`, `reporting_level`, `sync_policy`, and `management_file_update`.
- Add specialist output contracts for training, QA, engineering, and PM coordination.
- Add guidance for evidence pointers over evidence copies while preserving rigorous gates.
- Add eval coverage for compressed PM updates, state-change sync, automation quiet status, and low-token configuration.

## 0.1.0-beta.4 - 2026-07-17

Add the Lessons Learned Memory Protocol.

- Add `LESSONS_LEARNED.md` as a required project-memory file for compact corrections.
- Update project initialization to include lessons learned even in the minimal profile.
- Add guidance for category-scoped lesson retrieval across server/training, Windows/PowerShell, Git, code/dataflow, QA, and release/privacy tasks.
- Add task-report and project-tree hooks for corrections and lessons.
- Add eval coverage for server command corrections, Windows command lessons, QA/code lessons, and avoiding unnecessary full lessons reads.

## 0.1.0-beta.3 - 2026-07-17

Add Engineering Delivery Gates for substantial research engineering work.

- Add the engineering state machine from `ASSIGNED` through `EXPERIMENT_ENABLED`.
- Add `engineering_delivery_gates.md` with producer-to-consumer, formal config path, checkpoint compatibility, optimizer/trainable parameter, config diff, stale wording, and consistency checks.
- Update task, report, registry, project status, and project tree templates to track engineering gates and ownership.
- Add eval coverage for incomplete handoffs, formal-path enablement, server smoke separation, and large engineering-task splitting.

## 0.1.0-beta.2 - 2026-07-17

Update the public beta with management profiles.

- Add `local-light`, `research-orchestrated`, `parallel-engineering`, and `release-prep` profiles.
- Add profile behavior guidance to core workflow and thread orchestration reference.
- Extend `PROJECT_CONFIG.md` with profile selection, defaults, and overrides.
- Add beta eval coverage for profile inference, release prep, parallel engineering, and disabled thread orchestration.

## 0.1.0-beta.1 - 2026-07-17

Initial public beta.

- Package `research-project-manager` as a standalone public skill.
- Include project-control templates, orchestration references, initialization script, and beta evals.
- Add version marker and Codex UI metadata.
