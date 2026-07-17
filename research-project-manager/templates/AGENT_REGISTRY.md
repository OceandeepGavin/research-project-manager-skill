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
- Every completed task should produce a report under `reports/`.
- Escalate unclear scientific goals before implementation.

## Roles

| Role | Responsibility | Typical Outputs | Allowed Areas | Notes |
| --- | --- | --- | --- | --- |
| Research Scientist | Novelty, literature, hypotheses, experiment design | Literature notes, design memo | Notes, protocols, reports |  |
| Literature Scout | Paper search, related-work mapping, citation trails | Paper matrix, gap analysis | Literature notes, reports |  |
| Engineering Lead | Architecture, integration, code review | Architecture plan, review report | Code plans, review docs |  |
| Data Engineer | Data inventory, preprocessing, QC | Data manifest, QC report | Data docs, preprocessing docs |  |
| Model Engineer | Model code, metrics, inference | Implementation plan, model changes | Model files, metric files |  |
| Training Engineer | GPU runs, configs, logs | Run plan, run summary | Configs, logs, reports |  |
| Evaluation Scientist | Benchmarks, statistics, validity | Evaluation protocol, analysis report | Eval docs, result summaries |  |
| Experiment Coordinator | Experiment matrix, ablations, run bookkeeping | Parallel work plan, run tracker | Experiment docs, reports |  |
| Publication Lead | Manuscript, figures, journal fit | Outline, figure plan, submission checklist | Manuscript docs, figure docs |  |

## Active Assignments

| Task ID | Role | Owner | Scope | Files | Report |
| --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |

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
