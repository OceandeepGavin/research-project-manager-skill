# Research Project Manager Skill

Productized Codex skill for coordinating long-running scientific and AI research projects.

It helps preserve project memory, structure project-control files, coordinate specialist Codex tasks, track experiments and decisions, and keep research goals connected to engineering, analysis, figures, and manuscript work.

## Beta

Current beta version: `0.1.0-beta.5`

This release is intended for beta testers. Expect the workflow, templates, and orchestration guidance to evolve based on real project use.

## Install

Install from GitHub after this repository is published:

```bash
scripts/install-skill-from-github.py --repo OceandeepGavin/research-project-manager-skill --ref v0.1.0-beta.5 --path research-project-manager
```

Or install from a GitHub URL:

```bash
scripts/install-skill-from-github.py --url https://github.com/OceandeepGavin/research-project-manager-skill/tree/v0.1.0-beta.5/research-project-manager
```

The skill will be available on the next Codex turn after installation.

## What It Includes

- `SKILL.md` - core research-project management workflow
- `references/` - thread orchestration and project-structure guidance
- `scripts/init_project.py` - helper for initializing project-control files
- `templates/` - reusable project memory, planning, experiment, and reporting files
- `evals/` - beta evaluation prompts and expected behaviors

## Versioning

This repository uses semantic versioning with prerelease beta tags:

- `v0.1.0-beta.1`, `v0.1.0-beta.2`, `v0.1.0-beta.3`, `v0.1.0-beta.4`, `v0.1.0-beta.5`, ...
- `v0.1.0` once the beta stabilizes

Keep the version in `research-project-manager/VERSION`, update `CHANGELOG.md`, commit, tag, and publish a GitHub Release for each beta.

## Beta Feedback

Please open a GitHub issue using the `Beta feedback` or `Install problem` template.

Useful beta feedback includes:

- where the skill triggers too often or not often enough
- which project files feel useful versus noisy
- whether multi-task coordination stays clear over time
- whether templates fit real research projects without over-constraining them
- any confusing or brittle instruction in `SKILL.md`

## License

MIT. See `LICENSE`.
