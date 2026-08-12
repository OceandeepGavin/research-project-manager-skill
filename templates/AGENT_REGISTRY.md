# Agent Registry

Last updated:

## Coordination Rules

- Assign one clear owner per task.
- Define allowed files before work starts.
- Do not let multiple agents edit the same file at the same time.
- For parallel work, define separate work packages and one integration owner.
- Distinguish long-lived Codex tasks/threads from short-lived subagents.
- Do not archive active Codex tasks.
- Do not send non-urgent management messages to active coding, training, testing, deployment, or validation tasks.
- Treat task consolidation as functional consolidation, not history merge.
- Model Engineer may submit `ENG_HANDOFF_CANDIDATE`, but may not self-declare engineering complete or ready for formal training.
- QA `PARTIAL` or `FAIL` reopens the original engineering task with the same task ID; do not hide unmet acceptance criteria as follow-up cleanup.
- Formal training requires `EXPERIMENT_ENABLED`, not merely local tests, QA pass, or server access.
- Routine cross-thread updates should use compressed output contracts and artifact paths; full reports are reserved for handoff, QA PASS/FAIL, blockers, training authorization, completed experiments, or decision changes.
- Do not broadcast the same long update to every role. Notify only the next necessary owner unless durable project state changed.
- Every completed task should produce a report under `reports/`.
- A specialist thread final answer alone is not a durable handoff. The result must be written to a report/artifact path and promoted into project memory when it changes future work.
- If a memory layer exists, current state changes should update `memory/STATE.md` and `memory/TASKS.md`; durable experiment conclusions should update `memory/EXPERIMENTS.md`; reusable pitfalls should update `memory/KNOWLEDGE.md`.
- Escalate unclear scientific goals before implementation.

## Roles

| Role | Responsibility | Typical Outputs | Allowed Areas | Notes |
| --- | --- | --- | --- | --- |
| Research Scientist | Novelty, literature, hypotheses, experiment design | Literature notes, design memo | Notes, protocols, reports |  |
| Literature Scout | Paper search, related-work mapping, citation trails | Paper matrix, gap analysis | Literature notes, reports |  |
| Engineering Lead | Architecture, integration, code review, dataflow contracts | Architecture plan, review report, integration gate decision | Code plans, review docs | Owns engineering gate interpretation |
| Data Engineer | Data inventory, preprocessing, QC | Data manifest, QC report | Data docs, preprocessing docs |  |
| Model Engineer | Model code, metrics, inference | Implementation plan, model changes, handoff candidate report | Model files, metric files | Can submit `ENG_HANDOFF_CANDIDATE`; cannot mark final completion |
| Training Engineer | GPU runs, configs, logs | Run plan, server smoke report, run summary | Configs, logs, reports | Can mark `SERVER_SMOKE_PASS`; trains only approved SHA/tag |
| Evaluation Scientist | Benchmarks, statistics, validity | Evaluation protocol, analysis report | Eval docs, result summaries |  |
| Experiment Coordinator | Experiment matrix, ablations, run bookkeeping | Parallel work plan, run tracker | Experiment docs, reports |  |
| Publication Lead | Manuscript, figures, journal fit | Outline, figure plan, submission checklist | Manuscript docs, figure docs |  |

## Engineering Gate Ownership

| Gate | Primary Owner | Reviewer/Approver | Evidence Required |
| --- | --- | --- | --- |
| ASSIGNED | Project Manager / Engineering Lead | User/PI if scope is unclear | Task scope, files, acceptance criteria |
| IMPLEMENTING | Model Engineer / Integration Engineer | Engineering Lead | Work-in-progress report when needed |
| ENG_HANDOFF_CANDIDATE | Model Engineer / Integration Engineer | QA | Candidate report with dataflow, config, tests, unresolved items |
| QA_PASS | QA | Engineering Lead / PM | Independent QA evidence, not only self-authored tests |
| INTEGRATION_READY | Engineering Lead / PM | Training Engineer if server-facing | Config/docs/checkpoint compatibility and merge/deploy candidate |
| SERVER_SMOKE_PASS | Training Engineer | PM / Engineering Lead | Clean checkout, approved commit SHA/tag, GPU/server smoke evidence |
| EXPERIMENT_ENABLED | Project Manager | User/PI if high-cost run | All required gates passed and formal run plan approved |

## Compressed Output Contracts

Use these for routine updates. Full reports are still required for formal handoff, QA PASS/FAIL, failed gates, training authorization, completed experiments, result interpretation, or project decision changes.

| Role | Routine Output Contract |
| --- | --- |
| Project Manager | `STATE / DECISION / NEXT / WHO` |
| Engineering Lead | `SHA / CHANGED_FILES / PASS / BLOCKER / NEXT_OWNER` |
| Model Engineer | `SHA / CHANGED_FILES / PASS / BLOCKER / NEXT_OWNER` |
| QA | `PASS_or_FAIL / BLOCKER / EVIDENCE_PATH / NEXT_OWNER` |
| Training Engineer | `STATE / RUN / GPU / STEP / LOSS / NEXT` |
| Evaluation Scientist | `STATE / METRIC_OR_RESULT / BLOCKER / ARTIFACT / NEXT` |
| Data Engineer | `STATE / DATASET_OR_SPLIT / BLOCKER / ARTIFACT / NEXT` |
| Publication Lead | `STATE / SECTION_OR_FIGURE / BLOCKER / ARTIFACT / NEXT` |

## Active Assignments

| Task ID | Role | Owner | Scope | Files | Report |
| --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |

## Durable Handoff Checklist

| Item | Required? | Evidence |
| --- | --- | --- |
| Report or artifact path exists | Yes |  |
| Current state promoted to memory when applicable | Yes if `memory/` exists |  |
| Task board row updated for durable state change | Yes |  |
| Project tree/status branch updated only if project-level state changed | Conditional |  |
| Thread final answer used only as fresh unresolved context | Yes |  |

## Codex Task Registry

| Role | Task Title | Thread ID | Lifecycle | Pinned | Current Assignment | Files/Assets Owned | Must Not Do | Reviewer | Last Synchronized | Archive Condition |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Project Manager | `<Project>｜项目总控与集成` |  | Core/Permanent | Yes |  | Project control files | Do not overwrite specialist outputs without review | User/PI |  | Archive only when project closes |
| Research Design | `<Project>｜实验设计与证据规划` |  | Core/Permanent | Optional |  | Experiment plans, evidence standards | Do not report predicted values as real results | Project Manager |  | Archive when design is superseded and documented |
| Engineering Lead | `<Project>｜模型工程（代码实现）` |  | Core/Permanent or Active Specialist | Optional |  | Code ownership as assigned | Do not modify training/server state without coordination | Project Manager/Reviewer |  | Archive only after handoff or project closure |
| Training | `<Project>｜训练运行与服务器` |  | Active Specialist | Optional |  | Training configs, logs, server run reports | Do not train uncommitted or unreviewed code | Engineering Lead |  | Archive when runs finish and reports are integrated |
| QA | `<Project>｜模块QA与验收` |  | Active Specialist | Optional |  | QA reports, test evidence | Do not change implementation while reviewing | Engineering Lead |  | Archive when acceptance report is integrated |
| Results | `<Project>｜结果评估与统计` |  | Active Specialist | Optional |  | Real checkpoint/log/image/statistical outputs | Do not treat estimates as real results | Research Design/PM |  | Archive when results are integrated |
| Publication | `<Project>｜论文与投稿` |  | Core/Permanent | Optional |  | Manuscript and submission docs | Do not invent unsupported claims | Project Manager/PI |  | Archive after submission/revision closure |

## Functional Consolidation Log

| Date | Retained Thread | Archived/Reduced Thread | Reason | Conclusions Moved To | Open Responsibility Transferred To |
| --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |

## Interrupted/SystemError Recovery Log

| Date | Thread ID | Observed State | Likely Cause | Recovery Instruction Sent | Outcome |
| --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |
