<div align="center">
  <img src="assets/logo.svg" alt="BuildMate Logo" width="220" />
</div>

# Getting Started with BuildMate

This guide walks you through setting up BuildMate `v1.8` in under two minutes.

## 1. Keep BuildMate Separate from Your Project

Download [`BuildMate-v1.8-GitHub.zip`](https://github.com/mrprdinesh810-bot/BuildMate/releases/download/v1.8.0/BuildMate-v1.8-GitHub.zip) and extract it to a dedicated folder (for example, `tools/BuildMate/`), separate from your app's project folder.

## 2. Run the Offline Integrity Check (Optional)

If you have Python 3.10+ installed:

```bash
python scripts/validate_skill.py . --buildmate
python scripts/selftest.py
```

On Windows, you can use `py` instead of `python`.

## 3. Start Your First Project

### File-Aware Agents (Antigravity, Claude Code, Codex, Cursor)
Point your agent to `SKILL.md` and send:

```text
Use BuildMate in Guided mode. Read SKILL.md first.
My idea is: [describe your project].
Explain what you understood, ask me any missing questions, and wait before picking a language or writing code.
```

### Chat-Only AI Interfaces
1. Paste the full contents of `assets/Portable.txt`.
2. Add your idea at the bottom and ask the AI to start at Step 1 (confirm understanding and ask key questions).

### Custom Python Interfaces
Use `scripts/bridge.py`, `scripts/adapt.py`, and `scripts/host.py`. See [references/portable.md](../references/portable.md) for the v1.8 host contract and stage audits.

## 4. Resuming Later

If you enable project memory, BuildMate saves `PROJECT.md`, `PLAN.md`, `PROGRESS.md`, `TECHNICAL.md`, and `HANDOFF.md` inside your project folder. In a new chat, point the AI to `SKILL.md` and ask it to resume using `references/resume.md`.
