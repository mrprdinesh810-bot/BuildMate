# Compatibility Guide

BuildMate is a portable instruction skill (`SKILL.md`), not a standalone runtime. Actual capabilities depend on your AI host and the permissions you grant.

## Verified vs. General Integration Guidance

| Component | Status | Notes |
| :--- | :--- | :--- |
| **Package structure & helper scripts** | **Verified** | Checked offline with `scripts/validate_skill.py` and 22 `scripts/selftest.py` tests on Python 3.10+. |
| **Antigravity / Cursor** | **General guidance** | Reference `SKILL.md` with its sibling `references/` and `assets/` folders; verify workspace read/write rules. |
| **Claude Code** | **General guidance** | Ask to use BuildMate and approve local file/command permissions when prompted. |
| **ChatGPT / Codex** | **General guidance** | Select BuildMate where installed; keep cloud workspace files separate from your local machine. |
| **Local AI / Custom UI** | **General guidance** | Integrate via `scripts/bridge.py`, `scripts/adapt.py`, and `scripts/host.py` per [references/portable.md](../references/portable.md). |
| **Chat-Only AI Tools** | **General guidance** | Paste `assets/Portable.txt` as a compact fallback; run commands manually and mark untested steps. |

## Host Verification Checklist

Before starting a real project on any new host, test with a disposable folder:

1. Ask the agent to read `SKILL.md` and summarize one named guide.
2. Confirm it pauses at an approval gate instead of writing files immediately.
3. Separately verify read, write, command execution, and preview permissions using least privilege.

See [references/compatibility.md](../references/compatibility.md) for the core compatibility rules.
