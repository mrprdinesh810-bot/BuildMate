# BuildMate

Guide beginners from an idea to a tested app, game, website, tool, film or invention.

BuildMate (`v1.6`) is an AI agent skill designed to guide beginners from an idea to tested apps, sites, games, media, or tools—plus changes and recovery.

## Repository Structure

- `SKILL.md` — Core skill entrypoint, controls, and routing rules
- `agents/openai.yaml` — Agent interface metadata and policy configuration
- `assets/` — Project templates (`PROJECT.md`, `PLAN.md`, `PROGRESS.md`, `TECHNICAL.md`, `HANDOFF.md`, `security-report.md`) and `icon.svg`
- `references/` — Modular workflow, setup, testing, and security guides
- `scripts/` — Python helper scripts for environment checks, repository inspection, and skill validation

## Getting Started

Point your AI coding agent or skill runner to `SKILL.md` at the root of this repository, or invoke `$buildmate` as configured in `agents/openai.yaml`.
