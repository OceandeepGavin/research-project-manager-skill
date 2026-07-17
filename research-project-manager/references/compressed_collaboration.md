# Compressed Collaboration

Use this reference when a research project has multiple Codex tasks/threads, frequent PM sync, or token cost is becoming noticeable.

Compression does not lower rigor. It removes repeated narration. High-risk training, data, Git, privacy, QA, and scientific claims still require evidence-first work, but use report paths and concise gate summaries instead of copying full evidence chains.

## Default Routine Update

Use:

```text
STATE:
BLOCKER:
NEXT:
ARTIFACT:
```

Rules:

- omit `BLOCKER` if there is none
- ordinary PM updates to the user should usually be 3-5 lines
- do not repeat historical background, complete SHA/path/test lists, or full evidence chains
- use artifact/report paths instead of evidence copies
- copy necessary fields only when the receiver cannot access the artifact

Example:

```text
STATE: QA_PASS_RAW_HU_CONTRACT
ARTIFACT: reports/2026-07-17_raw_hu_contract_qa.md
NEXT: Training hard gate -> K smoke
```

## Reporting Levels

Use full handoff/report only for:

- formal engineering handoff
- QA PASS/FAIL
- failed gate or blocker
- training authorization
- completed experiment or result interpretation
- project decision change

Use compressed update for:

- routine progress
- supplemental evidence
- waiting/no-change status
- non-blocking observations
- "still running" updates

Do not turn every small event into a full report.

## Cross-Thread Sync Throttling

Sync across threads only when:

- state changed
- blocker appeared or resolved
- owner changed
- QA PASS/FAIL
- training start/stop/authorization
- artifact ready for next owner

Send the update only to necessary owners. Do not send the same long message separately to PM, QA, Training, and Engineering. Other threads should use report paths or wait for the final integrated conclusion.

## Management File Update Throttling

Do not update `TASK_BOARD.md`, `PROJECT_TREE.md`, or `LESSONS_LEARNED.md` for every intermediate evidence item.

Update management files only when durable state changes:

- blocked -> active
- active -> pass/fail
- training enabled/started/stopped
- accepted operating rule
- project claim, method, or experiment plan changed
- owner, artifact, or gate state changed

For non-durable state, write to the relevant report or let the specialist thread keep its own working notes.

## Specialist Output Contracts

Default compressed outputs:

Training:

```text
STATE:
RUN:
GPU:
STEP:
LOSS:
NEXT:
```

QA:

```text
PASS_or_FAIL:
BLOCKER:
EVIDENCE_PATH:
NEXT_OWNER:
```

Engineering:

```text
SHA:
CHANGED_FILES:
PASS:
BLOCKER:
NEXT_OWNER:
```

PM:

```text
STATE:
DECISION:
NEXT:
WHO:
```

Use full report only when a gate, blocker, or ownership transfer requires it.

## Automation And Heartbeats

Automatic follow-ups should not produce long summaries by default.

- no state change: `DONT_NOTIFY` or quiet status record
- meaningful state change: concise notification
- task complete, blocked, training started, training failed, QA PASS/FAIL: notify user

Heartbeat summaries should include only state, blocker if any, next action, and artifact path.

## Config Knobs

Recommended `PROJECT_CONFIG.md` values for low-token collaboration:

```text
token_policy: compressed
reporting_level: compact
sync_policy: state-change-only
management_file_update: durable-state-only
```

Meaning:

- `token_policy: compressed` - use short routine updates and artifact pointers
- `reporting_level: compact` - full reports only for gate/report triggers
- `sync_policy: state-change-only` - cross-thread messages only for durable changes
- `management_file_update: durable-state-only` - update control files only when project state changes

## Anti-Redundancy Enforcement

When entering an existing project:

1. Read `PROJECT_TREE.md`.
2. Read `PROJECT_STATUS.md`.
3. Read the current `TASK_BOARD.md` row.
4. Read one relevant report/code/doc artifact if needed.

Do not default to all Markdown, all reports, or all thread history. If a stable conclusion already exists in control files, do not re-prove it unless evidence conflicts or the user requests review.

## Backward Compatibility

Compressed mode does not remove rigorous/project-gate logic. It changes how evidence is referenced:

- report path over copied report
- concise gate summary over full test log
- owner-specific sync over broadcast
- durable management update over every intermediate event
