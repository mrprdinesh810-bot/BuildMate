# BuildMate 1.8
Extract the ZIP. Keep this folder together.

**If your AI can read files**, point it to SKILL.md and say “Use BuildMate in Guided mode. My idea is … Explain it back to me and wait.” Keep the project folder separate. The AI should ask before selecting a programming language or starting the plan.

**If your AI only accepts chat text**, paste assets/Portable.txt first. Add your idea. This compact version only guides the conversation. Paste a specific guide when necessary.

**For your own local interface**, read references/portable.md. Start with a read-only model. Test your setup by asking it to stop for plan approval and interrupting with a question. A new chat needs the saved notes to resume. Files and commands require a host that supports them.

To run an independent prototype trial, specify the goal, target device, choices you delegate, budget and stopping point. Keep private data out of shared prompts. Never give a model unrestricted system permissions.

For a local integrity check run python scripts/validate_skill.py . --buildmate and python scripts/selftest.py. On Windows you can use py instead of python. These checks do not certify any model or project.

## Using 1.8
A new project starts with idea confirmation. Group unanswered questions. Check overlooked essentials, including languages, frameworks, model, design, data and privacy. Explain choices. “I don't know” is pending. Confirm the whole requirement list before setup. Reopen changed decisions, even in autonomous mode. Delegate routine internal details only within agreed constraints.
For a small change reuse confirmed requirements. Read change, short plan, build, test and deliver. For complex work split into milestones. Experiments need research and a feasibility test first. Include only changed context. Use the opening of each guide, then details when relevant or uncertain. Security reviews always need the entire guide. Choose quality sections by risk (data, ui, game, hardware, automation, media, review, details). Read details for specialist coverage such as speech, research or story. Use the full film guide for media production.
For chat-only tools the portable prompt is a fallback. A local interface must implement state, approvals and tool restrictions itself. See references/portable.md. Python helpers are optional. They do not install or train a model.

## Version 1.8
Keep the skill separate from project files. For a new project ask the AI to read SKILL.md and begin in Guided mode. Keep the current question visible when interrupted. “I don't know” means explain options. Never decide important choices silently.
Read only the opening before the next heading plus one relevant section. Full security guides remain mandatory for imports. On discovery use questions with desktop, website, game, ai, media or hardware. At each stage check the opening's requirements silently. Ask about gaps before seeking approval. Carry forward agreed checkpoints, including manual reviews. For risky changes use test/critical and quality/recovery or performance. For professional work compare a real sample against the agreed reference. Save changed evidence and open issues. Never hide a failed result. Only a recorded explicit scope change can retire a requirement. Preserve the old result and rationale.
For small models send one task, exact format, boundary example and last error. Verify outside the model. Chat-only mode depends on instruction following. Optional Python hosts upgrading from 1.7 must pass stage audits as described in references/portable.md.
