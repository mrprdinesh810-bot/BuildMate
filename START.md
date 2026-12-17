# BuildMate 1.6
Extract the ZIP. Keep this folder together.

**If your AI can read files**, point it to SKILL.md and say “Use BuildMate in Guided mode. My idea is … Explain it back to me and wait.” Keep the project folder separate. The AI should ask before selecting a programming language or starting the plan.

**If your AI only accepts chat text**, paste assets/Portable.txt first. Add your idea. This compact version only guides the conversation. Paste a specific guide when necessary.

**For your own local interface**, read references/portable.md. Start with a read-only model. Test your setup by asking it to stop for plan approval and interrupting with a question. A new chat needs the saved notes to resume. Files and commands require a host that supports them.

To run an independent prototype trial, specify the goal, target device, choices you delegate, budget and stopping point. Keep private data out of shared prompts. Never give a model unrestricted system permissions.

For a local integrity check run python scripts/validate_skill.py . --buildmate and python scripts/selftest.py. On Windows you can use py instead of python. These checks do not certify any model or project.
