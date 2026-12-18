# Frequently Asked Questions

### Do I need to know programming?
No. BuildMate explains choices in plain English, avoids jargon where possible, and gives you concrete options whenever you are unsure.

### Is BuildMate free?
Yes. BuildMate is open-source under the [MIT License](../LICENSE).

### Does it work with local AI?
Yes. Local models and custom interfaces can use `references/portable.md`, `scripts/bridge.py`, `scripts/adapt.py`, or `assets/Portable.txt`.

### Does it train my AI model?
No. BuildMate only provides structured instructions and optional offline helper scripts at runtime. Model weights are never modified.

### Can it build an entire application?
BuildMate guides the full lifecycle from idea to delivery. Whether the AI can create files, run tests, and launch previews directly depends on your AI host's tools and permissions.

### Does it require internet?
No. All 46 skill files and Python helper scripts work offline. Internet is only needed if your chosen AI model or project packages require it.

### Can I continue a project in another conversation?
Yes. When project memory is enabled, BuildMate maintains `PROJECT.md`, `PLAN.md`, `PROGRESS.md`, `TECHNICAL.md`, and `HANDOFF.md` so a new chat can resume cleanly.

### What happens when the AI fails three times?
BuildMate enforces a three-attempt limit (`scripts/attempt_limit.py`). After three failed fixes or equivalent runs, it stops, shows what failed, and asks you how to proceed.

### Why keep the BuildMate folder separate from my project?
Keeping BuildMate separate prevents skill instructions from mixing with your app's source code and makes updating BuildMate easy without touching your project files.
