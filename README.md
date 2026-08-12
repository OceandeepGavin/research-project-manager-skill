# Research Project Manager Skill

Productized Codex skill for coordinating long-running scientific and AI research projects.

It helps preserve project memory, structure project-control files, coordinate specialist Codex tasks, track experiments and decisions, and keep research goals connected to engineering, analysis, figures, and manuscript work.

## Release

Current stable version: `0.1.0`

This is the first stable public release after the beta series. The skill is intended for real research project coordination while remaining conservative about privacy, release posture, training gates, and durable project state.

## Install

Install globally with the Skills CLI:

```bash
npx skills add OceandeepGavin/research-project-manager-skill -g -y
```

List the skill before installing:

```bash
npx skills add OceandeepGavin/research-project-manager-skill --list
```

The skill will be available on the next Codex turn after installation.

## What It Includes

- `SKILL.md` - core research-project management workflow
- `references/` - thread orchestration and project-structure guidance
- `scripts/init_project.py` - helper for initializing project-control files
- `templates/` - reusable project memory, planning, experiment, and reporting files
- `evals/` - evaluation prompts and expected behaviors

## Versioning

This repository uses semantic versioning:

- `v0.1.0` is the first stable public release.
- Earlier prereleases used `v0.1.0-beta.x`.

Keep the version in `VERSION`, update `CHANGELOG.md`, commit, tag, and publish a GitHub Release for each public version.

## Feedback

Please open a GitHub issue using the feedback or install-problem template.

Useful feedback includes:

- where the skill triggers too often or not often enough
- which project files feel useful versus noisy
- whether multi-task coordination stays clear over time
- whether templates fit real research projects without over-constraining them
- any confusing or brittle instruction in `SKILL.md`

## License

MIT. See `LICENSE`.
