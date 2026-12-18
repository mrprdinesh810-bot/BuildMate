# BuildMate

Guide beginners from an idea to a tested app, game, website, tool, film or invention.

BuildMate (`v1.8`) is an AI agent skill designed to guide beginners from an idea to tested apps, sites, games, media, or tools—plus changes and recovery.

## Repository Structure

- `SKILL.md` — Core skill entrypoint, controls, and routing rules
- `agents/openai.yaml` — Agent interface metadata and policy configuration
- `assets/` — Project templates (`PROJECT.md`, `PLAN.md`, `PROGRESS.md`, `TECHNICAL.md`, `HANDOFF.md`, `security-report.md`) and `icon.svg`
- `references/` — Modular workflow, setup, testing, and security guides
- `scripts/` — Python helper scripts for environment checks, repository inspection, and skill validation

## Getting Started

Download the repository ZIP and extract it. Keep the skill folder separate from your project. See [START.md](START.md) for local and chat-only options.

> Use BuildMate in Guided mode. My idea is [describe your project]. Explain what you understood and wait for confirmation.

Guided mode asks before major choices and pauses for review. Delegate routine decisions explicitly for autonomous trials. Tool access and enforcement depend on your AI host. Python integrations upgrading from earlier versions must provide stage audits as described in [the integration guide](references/portable.md).

From the repository root, run these offline checks with Python 3.10 or later.

```sh
python scripts/validate_skill.py . --buildmate
python scripts/selftest.py
```

These checks cover the package and helper logic. Verify each project's actual output separately.

## Agent entry point

Point your AI coding agent or skill runner to `SKILL.md` at the root of this repository, or invoke `$buildmate` as configured in `agents/openai.yaml`.
