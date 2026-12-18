# BuildMate Examples

> **Note:** The examples below are **illustrative conversations** showing how BuildMate structures discovery, decisions, and recovery.

## Example 1: Offline Windows File Organizer (Guided Mode)

1. **Idea & Confirmation:** User asks for an offline tool to organize `Downloads` by file type and date. BuildMate summarizes the goal and asks about preview mode, UI style (GUI vs CLI), duplicate handling, and an Undo log.
2. **Guided Choices:** User says *"I don't know"* for the language. BuildMate presents two options (Python + Tkinter vs C# WinForms) with a clear recommendation and waits.
3. **Hardest-Risk-First Plan:** BuildMate proposes testing safe file moves and the Undo log before building the UI.
4. **Build, Test & Review:** Each step is tested and paused for user confirmation before delivery.

## Example 2: Small Change to an Existing Project

```text
User: Use BuildMate to add a "Dry Run" checkbox to my existing organizer.

BuildMate:
  Using existing confirmed requirements. I will:
  1. Read references/change.md for small-change rules.
  2. Propose a short plan (UI checkbox + skip disk writes + preview count).
  3. Run regression tests on existing move and undo behavior.
  Approve this short plan?
```

## Example 3: Three-Attempt Retry Limit

When a bug fix fails 3 times in a row, BuildMate stops the loop instead of guessing indefinitely, reports the exact error and what was already tried, and asks you whether to adjust scope, try a different approach, or inspect logs together.
