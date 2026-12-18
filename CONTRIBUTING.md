# Contributing to BuildMate

Thank you for helping improve BuildMate! Because BuildMate is a structured AI agent skill with strict token and safety boundaries, contributions should stay focused, verifiable, and faithful to the core workflow.

## Ways to Contribute

- **Real-world feedback:** Share how BuildMate behaved on a real project using the [Real-World Feedback](.github/ISSUE_TEMPLATE/real_world_feedback.yml) template.
- **Bug reports:** Report broken helper scripts, confusing prompts, or missed edge cases via [Bug Report](.github/ISSUE_TEMPLATE/bug_report.yml).
- **Documentation improvements:** Clarify guides in `docs/` without duplicating `SKILL.md` or `references/`.
- **Helper & test improvements:** Keep `scripts/` dependency-free (Python 3.10+ standard library only) and add coverage in `scripts/selftest.py`.

## Before Opening a Pull Request

1. Fork the repository and create a branch from `main`.
2. Keep `SKILL.md` concise and avoid increasing runtime token usage unnecessarily.
3. Run the offline verification suite from the repository root:

```bash
python scripts/validate_skill.py . --buildmate
python scripts/selftest.py
```

4. Ensure no personal data, API keys, temporary files, or unrelated project artifacts are included.
5. Follow the [Code of Conduct](CODE_OF_CONDUCT.md).
