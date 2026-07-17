# Project Config

Last updated:

## Project Identity

Project name:

Project type:

- AI research
- Biomedical research
- Data analysis
- Method development
- Benchmark
- Manuscript
- Internal exploratory project
- Other:

Primary goal:


## Openness Policy

Code release:

- Open-source
- Private
- Delayed release
- Undecided
- Custom:

Data release:

- Public
- Restricted
- Synthetic only
- Internal only
- Unavailable
- Undecided
- Custom:

Model/checkpoint release:

- Public
- Restricted
- Private
- Undecided
- Custom:

Confidentiality or IP constraints:

- 

## Publication Intent

Current intent:

- Paper submission
- Preprint
- Internal report
- Open-source technical note
- Product validation
- Exploratory only
- Undecided
- Custom:

Target venue or audience:


## Management Preferences

Management profile:

- local-light
- research-orchestrated
- parallel-engineering
- release-prep
- Custom:

Profile notes:

-

Default profile behavior:

| Profile | Use when | Thread orchestration | Context policy | Task creation | Sync behavior |
| --- | --- | --- | --- | --- | --- |
| local-light | Small project, early exploration, or single workstream | Disabled unless requested | Minimal | Do not create Codex tasks | No cross-task sync |
| research-orchestrated | Long-running project with multiple durable roles | Enabled when tools are available | Minimal by default; broad only for integration/conflict | Explicit user request only | Quiet, non-interrupting |
| parallel-engineering | Code is the bottleneck and can be split safely | Enabled for engineering coordination | Minimal plus target code/worktree state | Explicit user request only | Sync only at boundaries/checkpoints |
| release-prep | Beta test, public release, submission, or handoff | Limited to release-critical roles | Minimal plus release/privacy artifacts | Avoid new tasks unless needed | Prefer reports/checklists over task messages |

Profile overrides:

| Setting | Current value | Notes |
| --- | --- | --- |
| Thread orchestration | default | enabled / disabled / ask |
| Quiet sync | enabled | non-urgent messages wait for idle/completed tasks |
| Allow new Codex tasks | explicit user request only | do not create permanent tasks for small questions |
| Allow archiving | completed inactive tasks only | never archive active tasks |
| Server operations | ask | no / ask / yes |
| Release posture | undecided | private / internal-beta / public |
| Context policy | minimal | minimal / broad-audit |

Documentation level:

- Light
- Standard
- Rigorous
- Custom:

Experiment rigor:

- Prototype
- Benchmark-grade
- Publication-grade
- Custom:

Parallelism preference:

- Conservative
- Parallel when safe
- Parallel-first
- Custom:

Review preference:

- Fast iteration
- Careful review before changes
- Publication-quality review
- Custom:

## Tooling And Resource Constraints

Compute:

Data access:

External services:

Budget/time constraints:


## Custom Rules

- 
