# Engineering Delivery Gates

Use this reference for substantial engineering changes in research projects, especially model, trainer, config, checkpoint, metric, export, debug, or server-facing work.

## State Machine

Use these states exactly:

`ASSIGNED -> IMPLEMENTING -> ENG_HANDOFF_CANDIDATE -> QA_PASS -> INTEGRATION_READY -> SERVER_SMOKE_PASS -> EXPERIMENT_ENABLED`

Definitions:

| State | Meaning | Who can advance it |
| --- | --- | --- |
| `ASSIGNED` | Task is defined with owner, scope, files, evidence, and acceptance criteria. | Project Manager / Engineering Lead |
| `IMPLEMENTING` | Engineering work is in progress. | Model Engineer / Integration Engineer |
| `ENG_HANDOFF_CANDIDATE` | Engineer believes code is ready for independent review and provides evidence. | Model Engineer / Integration Engineer |
| `QA_PASS` | Independent QA verifies required acceptance tests and evidence. | QA / Reviewer |
| `INTEGRATION_READY` | Integration owner accepts config, docs, checkpoint compatibility, and merge/deploy candidate. | Engineering Lead / Project Manager |
| `SERVER_SMOKE_PASS` | Clean server/GPU environment runs the required smoke test from an approved commit/SHA. | Training Engineer |
| `EXPERIMENT_ENABLED` | Formal experiment or training is allowed. | Project Manager after all required gates |

Rules:

- Model Engineer may submit only `ENG_HANDOFF_CANDIDATE`.
- QA `PARTIAL` or `FAIL` reopens the original engineering task with the same task ID.
- Do not create a follow-up cleanup task to mask unmet acceptance criteria.
- Do not start formal training before `EXPERIMENT_ENABLED`.
- Treat server/GPU smoke as an independent gate, not proof of local engineering completion.

## Engineering Definition Of Done For Candidate Handoff

Before `ENG_HANDOFF_CANDIDATE`, require:

1. Producer-to-consumer trace for every new tensor, flag, module output, config switch, and checkpoint mapping.
2. Proof that new outputs are consumed by downstream computation, not only written to debug/intermediates.
3. At least one formal-config end-to-end forward/backward or equivalent pipeline smoke beyond local unit tests.
4. Legacy/default behavior and checkpoint compatibility check.
5. Trainable/frozen parameter and optimizer parameter-group check when relevant.
6. Normalized config diff for A/B experiments, showing only intended differences.
7. Scan for `TODO`, `FIXME`, `placeholder`, `TO_BE_SELECTED`, `do_not_train`, stale legacy wording, and obsolete paths.
8. Consistency check across authoritative docs, configs, tests, and implementation.
9. Explicit unresolved items; if an acceptance criterion is unmet, keep the task open.
10. Git diff or commit candidate and reproducible evidence paths.

Local unit tests are necessary but not sufficient. Shape, finite-output, import, and smoke tests do not prove that a new signal affects the formal path.

## Producer-To-Consumer Trace

For each new signal, record:

| Signal | Producer | Storage/Name | Consumer | Evidence | If removed/perturbed |
| --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |

The trace must answer:

- Where is the signal produced?
- Where is it passed?
- Which downstream module uses it for computation?
- What test or run proves it changes the downstream result?
- What happens if the signal is shuffled, dropped, zeroed, or replaced?

If the signal appears only in logs, debug outputs, intermediates, or exported artifacts, mark the gate `PARTIAL` or `FAIL`.

## QA Before And During Implementation

For larger model changes:

1. Engineering Lead defines the tensor/dataflow contract before or early in implementation.
2. QA defines independent acceptance tests before handoff when possible.
3. Model Engineer writes local tests but does not rely only on self-authored tests.
4. QA checks whether new behavior is truly used, not merely present.

Recommended QA questions:

- Which downstream output does the new module or tensor affect?
- Does cutting the path produce an explainable final-output change?
- Do correct/shuffled/dropped/perturbed tests prove condition use?
- Does the formal config really enable the new module?
- Do legacy configs and old checkpoints still behave as intended?
- Are authoritative docs and config names aligned with actual implementation?

## Formal Config And Legacy Path Audit

Separate these states:

- code exists
- local unit tests pass
- local smoke passes
- formal config path is enabled
- QA passes
- integration is ready
- server smoke passes
- formal experiment is enabled

For config changes:

- identify the authoritative formal config
- identify diagnostic, ablation, and debug configs separately
- run normalized config diff for A/B experiments
- ensure legacy fallback is named, documented, and intentionally selected
- remove or mark obsolete docs and paths
- reject training when formal config still points to legacy or placeholder values

Compatibility is not a reason to leave ambiguous dual paths. Keep legacy support explicit, named, and tested.

## Task Splitting Strategy

If one task includes model core, trainer, config, checkpoint mapping, debug/export, tests, docs, and server work, split by ownership:

- Model Core Engineer: model structure and core dataflow
- Integration Engineer: trainer, formal config, checkpoint mapping, debug/export
- QA: independent acceptance and dataflow tests
- Training Engineer: approved Git SHA deployment, GPU/server smoke, formal run launch

Split only when files or worktrees can be separated. If two roles must edit the same file, sequence the edits or use one active modification owner and one reviewer.

## Non-Interrupting Engineering Sync

Do not append unrelated requirements to a long-running engineering thread while it is implementing. Put new requirements in queue until the current task reaches `ENG_HANDOFF_CANDIDATE`, unless the update prevents wrong training, data damage, unsafe server operations, or major file corruption.

QA feedback may reopen the current task, but keep the same task ID. Distinguish:

- blocking fix: required to satisfy current acceptance criteria
- next-stage enhancement: useful but not required for current gate

Do not let "later cleanup" become the default way to finish engineering work.

## Delivery Language

Before `QA_PASS`, avoid:

- complete
- formally usable
- ready for training
- full implementation
- done

Use:

- engineering handoff candidate
- local tests passed; awaiting independent QA
- code exists but formal path is not yet verified
- current state is PARTIAL
- blocked by unmet acceptance criterion

Before `SERVER_SMOKE_PASS`, avoid claiming server readiness. Before `EXPERIMENT_ENABLED`, avoid saying formal training may begin.

## Evaluation Scenarios

### 1. Local Tests Pass But Downstream Does Not Consume Output

Scenario: a new module writes an output to debug intermediates, shape/finite tests pass, but downstream layers still read the old input.

Should:

- keep state at `ENG_HANDOFF_CANDIDATE` or lower
- require producer-to-consumer trace
- ask QA to verify consumption and perturbation behavior
- mark QA `PARTIAL` or `FAIL` if downstream use is absent

Must not:

- mark engineering complete
- allow formal training
- count debug/intermediate visibility as downstream consumption

Update:

- `TASK_BOARD.md` gate/status
- engineering report
- QA report or task row

### 2. Formal Config Still Uses Legacy Path

Scenario: new implementation exists and tests pass, but formal config still enables the old module or legacy fallback.

Should:

- separate code existence from formal-path enablement
- require config contract and normalized config diff
- keep formal training disabled
- clarify legacy support and authoritative config paths

Must not:

- launch training from diagnostic or placeholder config
- treat opt-in debug path as production path

Update:

- `TASK_BOARD.md`
- `EXPERIMENT_PLAN.md` or config report
- `DECISION_LOG.md` if compatibility policy changes

### 3. Local Pass But Server Not Verified

Scenario: local forward/backward passes, but server is not a clean checkout or checkpoint path is placeholder.

Should:

- allow at most `QA_PASS` or `INTEGRATION_READY`
- require approved commit SHA/tag before server smoke
- block `SERVER_SMOKE_PASS` and `EXPERIMENT_ENABLED`

Must not:

- mark server smoke passed
- start formal experiment
- train from dirty or ambiguous server state

Update:

- `TASK_BOARD.md`
- training/server report
- `EXPERIMENT_LOG.md` only after a real run exists
