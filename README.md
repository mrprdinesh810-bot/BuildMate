<div align="center">

<img src="docs/assets/banner.svg" alt="BuildMate v1.8 — Meet Bolt, your structured AI builder" width="100%" />

<h3>Big ideas. Small steps. Fewer bugs.</h3>

<p>
  Meet <strong>Bolt</strong> — your structured AI builder workflow. BuildMate guides beginners and builders from a rough idea to a tested app, website, game, automation, media project, or hardware prototype without silent guesswork or runaway edits.
</p>

<p>
  <a href="https://github.com/mrprdinesh810-bot/BuildMate/releases/tag/v1.8.0"><img src="https://img.shields.io/badge/release-v1.8.0-6EE7B7?style=for-the-badge&labelColor=1E2022" alt="Release v1.8.0" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-F3F4F6?style=for-the-badge&labelColor=1E2022" alt="MIT License" /></a>
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/python-3.10%2B-FBBF24?style=for-the-badge&labelColor=1E2022" alt="Python 3.10+" /></a>
  <a href="https://github.com/mrprdinesh810-bot/BuildMate/releases/download/v1.8.0/BuildMate-v1.8-GitHub.zip"><img src="https://img.shields.io/badge/download-v1.8.0_ZIP-6EE7B7?style=for-the-badge&labelColor=1E2022" alt="Download v1.8.0 ZIP" /></a>
</p>

<p>
  <a href="#quick-start">Quick Start &amp; Download</a> ·
  <a href="#what-is-buildmate">What Is BuildMate</a> ·
  <a href="#how-buildmate-works">How It Works</a> ·
  <a href="#real-example">Real Example</a> ·
  <a href="#guided-vs-autonomous-mode">Modes</a> ·
  <a href="#real-world-feedback">Feedback</a> ·
  <a href="#faq">FAQ</a>
</p>

</div>

> **Quick Start &amp; Download:** Grab [`BuildMate-v1.8-GitHub.zip`](https://github.com/mrprdinesh810-bot/BuildMate/releases/download/v1.8.0/BuildMate-v1.8-GitHub.zip), extract it into its own folder, point your AI to `SKILL.md`, and say: *"Use BuildMate in Guided mode. My idea is [your project]. Explain what you understood and wait."* — or jump to [full setup instructions](#quick-start).

---

## What Is BuildMate?

**BuildMate (`v1.8`)** is a lightweight, plain-English workflow skill (`SKILL.md`) for AI coding assistants and local AI hosts. Instead of letting an AI immediately guess your tech stack and generate dozens of untested files, BuildMate gives your AI a structured engineering process: **confirm the idea, ask the missing questions, let you choose the tools, agree on a plan, build one verified step at a time, and stop for your review.**

---

## Why BuildMate Exists

Without structure, AI coding often turns a simple request into a mystery novel:

<table>
<tr>
<th width="50%">Unstructured AI Prompting</th>
<th width="50%">BuildMate-Guided Workflow</th>
</tr>
<tr>
<td>

```text
User: Build me an app.
AI:   Absolutely! Starting right now!

[47 files, 3 frameworks, and 2 databases later...]

User: Where is the app?
AI:   Great question! Let's rewrite everything
      in a different framework!
```

</td>
<td>

```text
User: Use BuildMate in Guided mode.
      My idea is a Windows file organizer.
AI:   Here is what I understood. Let's clarify
      3 missing details before I touch any code.
User: Looks right — let's use Python.
AI:   Plan ready. Approve step 1 to begin?
```

</td>
</tr>
</table>

BuildMate replaces blind enthusiasm with clear checkpoints, honest test results, and user-controlled decisions.

---

## What Can You Build?

BuildMate adapts its discovery questions, planning depth, and quality checks to the kind of project you are creating:

| Category | Examples | Domain Guidance Included |
| :--- | :--- | :--- |
| **Websites & Web Apps** | Landing pages, dashboards, internal tools, portals | `website`, `ui`, `data` |
| **Desktop Applications** | Offline utilities, file organizers, local studio apps | `desktop`, `storage`, `ui` |
| **Mobile Applications** | Companion apps, utility tools, cross-platform prototypes | `ui`, `data`, `review` |
| **Games** | 2D/3D prototypes, puzzle games, interactive experiences | `game`, `performance`, `review` |
| **AI Tools & Agents** | Local assistants, document helpers, custom interfaces | `ai`, `portable`, `security` |
| **Automation** | Scheduled scripts, data pipelines, workflow bots | `automation`, `recovery`, `test` |
| **Videos & Images** | Storyboarded films, visual assets, creative media | `video`, `film`, `speech`, `story` |
| **Hardware Prototypes** | Microcontroller setups, sensor rigs, physical builds | `hardware`, `electronics` |
| **Research & Inventions** | Feasibility spikes, experiments, reference comparisons | `research`, `experimental` |

> **Note:** BuildMate provides the structured instructions and verification rules. What the AI can actually execute (editing files, running commands, calling APIs, or rendering media) depends on your **AI host** and the tools you grant it.

---

## How BuildMate Works

<div align="center">
  <img src="docs/assets/workflow.svg" alt="BuildMate 11-Stage Guided Pipeline" width="100%" />
</div>

Every new project follows an explicit 11-stage path with clear exit checks and a hard 3-attempt cap on debugging loops:

<details>
<summary><strong>View Animated Walkthrough &amp; Technical Mermaid Flowchart</strong></summary>

<br />

<div align="center">
  <img src="docs/assets/workflow.gif" alt="Animated BuildMate Workflow with Bolt" width="640" />
</div>

```mermaid
flowchart LR
    A["1. Idea"] --> B["2. Understanding"]
    B --> C["3. Questions"]
    C --> D["4. Technology Choices"]
    D --> E["5. Preparation"]
    E --> F["6. Planning"]
    F --> G{"7. User Approval"}
    G -- "Revise" --> F
    G -- "Approved" --> H["8. Building"]
    H --> I["9. Testing"]
    I -- "Fail (Attempt 1-3)" --> R["Fix & Re-test"]
    R --> I
    R -- "3 Failed Fixes" --> S["Stop & Ask User"]
    I -- "Pass" --> J["10. Human Review"]
    J -- "Changes Needed" --> H
    J -- "Accepted" --> K["11. Delivery"]

    style A fill:#1E2022,stroke:#6EE7B7,color:#F3F4F6
    style D fill:#1E2022,stroke:#FBBF24,color:#F3F4F6
    style G fill:#1E2022,stroke:#FBBF24,color:#F3F4F6
    style J fill:#1E2022,stroke:#FBBF24,color:#F3F4F6
    style S fill:#1E2022,stroke:#FB7185,color:#F3F4F6
    style K fill:#1E2022,stroke:#34D399,color:#F3F4F6
```

</details>

---

## Core Features

<div align="center">
  <img src="docs/assets/features.svg" alt="BuildMate Core Features Overview" width="100%" />
</div>

- **Intelligent Requirement Discovery** — Confirms what it understood, groups unanswered questions, and checks overlooked essentials (language, framework, data, design, and privacy).
- **Guided & Autonomous Modes** — Waits for your confirmation at major checkpoints by default, or delegates only the specific routine choices you authorize.
- **Selective Instruction Loading** — Reads `SKILL.md` plus only the opening and relevant section of each guide (`references/NAME.md`), keeping context focused.
- **Token-Efficient Workflow** — Optional Python helpers (`scripts/bridge.py`, `scripts/adapt.py`) let local hosts fetch only the exact guide needed per stage.
- **Mandatory Clarification** — If you say *"I don't know"*, BuildMate explains two concrete options and a recommendation instead of silently guessing.
- **User-Controlled Decisions** — Never picks your programming language, spends money, deletes data, publishes, or shares private data without explicit consent.
- **Hardest-Risk-First Development** — Tackles uncertain or high-risk pieces and feasibility checks before building everything around them.
- **Three-Attempt Retry Limit** — Stops after 3 failed fixes or equivalent runs, reports what failed honestly, and asks how you want to proceed.
- **Automated & Human Verification** — Combines automated tests with grouped manual review checkpoints and never hides a failed result.
- **Optional Offline Project Memory** — Tracks `PROJECT.md`, `PLAN.md`, `PROGRESS.md`, `TECHNICAL.md`, and `HANDOFF.md` locally when memory is enabled.
- **Security Inspection** — Requires full `references/security.md` review (and SkillSpector checks) before importing external skills, plugins, or code.
- **Regression Testing** — Verifies existing behavior still passes after changes, using `test/critical` and `quality/recovery` for risky edits.
- **Cross-Model Portability** — Works across file-aware coding agents, custom Python hosts, and chat-only AI tools (`assets/Portable.txt`).

---

## Quick Start

> **Compatibility Distinction:** BuildMate's offline package structure and Python helper logic are **verified** with `validate_skill.py` and 22 `selftest.py` unit tests on Python 3.10+. Agent-specific setup steps below are **general integration guidance** — always verify your host's permissions and file access on a disposable test project first (see [docs/COMPATIBILITY.md](docs/COMPATIBILITY.md)).

### 1. Get BuildMate

**Option A — Download Release ZIP (Recommended for beginners)**
1. Download [`BuildMate-v1.8-GitHub.zip`](https://github.com/mrprdinesh810-bot/BuildMate/releases/download/v1.8.0/BuildMate-v1.8-GitHub.zip).
2. Extract it into its own folder (keep the BuildMate skill folder **separate** from your project folder).

**Option B — Git Clone**
```bash
git clone https://github.com/mrprdinesh810-bot/BuildMate.git
```

**Verify Local Integrity (Optional, Python 3.10+)**
```bash
python scripts/validate_skill.py . --buildmate
python scripts/selftest.py
```

### 2. Use With Your AI Assistant

<details>
<summary><strong>File-Aware AI Agents (Antigravity, Claude Code, Codex, Cursor)</strong></summary>

Point your agent to `SKILL.md` at the root of the BuildMate folder (or invoke `$buildmate` where supported by `agents/openai.yaml`), then paste:

```text
Use BuildMate in Guided mode. Read SKILL.md first.
My idea is: [describe what you want to build].
Explain what you understood, list any missing questions, and wait for my confirmation before choosing a language or writing code.
```

- **Antigravity / Cursor:** Reference `SKILL.md` with its sibling `references/` and `assets/` folders if auto-discovery does not trigger.
- **Claude Code:** Confirm local file read/write and command permission prompts when prompted by the host.
- **ChatGPT / Codex:** Select BuildMate where installed, and keep cloud workspace files distinct from your local machine.

</details>

<details>
<summary><strong>Local AI Interfaces & Custom Python Hosts</strong></summary>

BuildMate includes optional Python helpers (`scripts/bridge.py`, `scripts/adapt.py`, `scripts/host.py`) so your host application owns state, approvals, and stage audits:

```bash
python scripts/bridge.py prompt idea
python scripts/adapt.py contract < assets/Acceptance.json
```

See [references/portable.md](references/portable.md) for the v1.8 host contract, stage audit flags, and `bridge.py verify` usage.

</details>

<details>
<summary><strong>Chat-Only AI Tools (No File Access)</strong></summary>

1. Open `assets/Portable.txt` and paste its contents into a new chat.
2. Add your project idea right below it:

```text
My idea is: [describe your project].
Please start at Step 1: confirm what you understood and ask me the key missing questions.
```

3. When the AI asks for a specific guide (such as `references/plan.md`), paste that guide's text. Mark any commands you cannot run locally as untested.

</details>

---

## Real Example

> *The transcript below is an **illustrative conversation** showing how BuildMate guides a beginner building an offline Windows file organizer.*

```text
User: Use BuildMate in Guided mode. My idea is an offline Windows tool that
      organizes my messy Downloads folder by file type and date.

BuildMate:
  Here is what I understood:
  - Goal: An offline Windows utility to sort files in a chosen folder by file type and date.
  - Constraints: Runs locally with no internet required.

  Before we pick tools or plan, here are 4 quick questions:
  1. Should it move files immediately, or show a preview and ask before moving?
  2. Do you want a simple clickable window (GUI), or a command-line script?
  3. How should duplicate filenames be handled (rename, skip, or ask)?
  4. Should it include an "Undo last run" log so you can revert moves safely?

User: Preview first, simple window, rename duplicates, and definitely an Undo log!
      I don't know what programming language to use.

BuildMate:
  Got it — preview mode, GUI, safe rename on duplicates, and an Undo log.
  Since you're unsure about the language, here are two solid options:
  - Option A (Recommended): Python with Tkinter (built into Python, easy to inspect
    and test offline, zero extra frameworks needed).
  - Option B: C# / .NET WinForms (native Windows look, requires .NET SDK).
  Which one would you like to use?

User: Option A (Python).

BuildMate:
  Great. Next, I'll prepare the project folder and write a step-by-step PLAN.md
  starting with the highest-risk piece (safe move + Undo log verification) before
  building the window. Ready for me to draft the plan?
```

---

## Guided vs Autonomous Mode

| Aspect | Guided Mode *(Default)* | Autonomous Mode *(Explicit Opt-In)* |
| :--- | :--- | :--- |
| **Starting behavior** | Default for every new project | Requires explicit user instruction & scope |
| **Major decisions** | Stops and asks you (with options if unsure) | Delegates only the routine choices you name |
| **Plans & milestones** | Waits for your approval before building | Proceeds through authorized steps until milestone/stop |
| **Privacy & destructive actions** | Always asks consent (spend, delete, publish, share) | Always asks consent (spend, delete, publish, share) |
| **Failed fixes** | Stops at 3 failed attempts and asks | Stops at 3 failed attempts and asks |
| **Human review gates** | Pauses for your verification & acceptance | Still pauses for required human checks & missing proof |

---

## Token Efficiency

Instead of dumping a massive manual into every prompt, BuildMate splits instructions into focused modules:

1. **`SKILL.md` (10 lines)** acts as the compact router.
2. **Opening-first reading:** At each stage, the agent reads only the opening summary of the relevant guide (`references/NAME.md`) plus the specific section needed for the current task (e.g., `quality/recovery` or `plan/details`). Full security guides remain mandatory when reviewing external imports.
3. **On-demand host bridge:** Custom local interfaces can call `python scripts/bridge.py prompt <stage>` and track `core_sha256` so unchanged core instructions are not needlessly resent.

*(BuildMate avoids fabricated token-percentage claims; actual token usage depends on your model, host caching, and conversation length.)*

---

## Safety and Privacy

- **Explicit Consent Gates:** Requires fresh user approval before spending money, deleting files, publishing code, or sharing private data.
- **Backups & Scope Protection:** Preserves existing files and backups; only an explicit, recorded scope change can retire an agreed requirement.
- **External Skill Inspection:** Any imported skill, plugin, or third-party code must pass a full `references/security.md` + SkillSpector review before use.
- **3-Attempt Circuit Breaker:** Stops repeating broken fixes after 3 failed attempts (`scripts/attempt_limit.py`) so the AI cannot spiral.
- **No Hidden Failures:** Requires real command/test evidence (`scripts/bridge.py verify`) and never masks a failed check.

---

## Project Structure

```text
BuildMate/
├── SKILL.md                  # Core skill entrypoint, routing rules, and safety gates (10 lines)
├── START.md                  # Quick-start instructions for file-aware, chat-only, and local hosts
├── agents/
│   └── openai.yaml           # Agent interface metadata ($buildmate) and policy config
├── assets/                   # Project memory templates (PROJECT, PLAN, PROGRESS, TECHNICAL, HANDOFF)
│   ├── Acceptance.json       # Acceptance contract template for verification
│   ├── Portable.txt          # Compact fallback prompt for chat-only AI tools
│   └── icon.svg              # Skill icon
├── references/               # 23 modular guides (idea, questions, choice, plan, build, test, security, etc.)
├── scripts/                  # 11 Python helpers (validate_skill.py, selftest.py, bridge.py, adapt.py, host.py)
├── docs/                     # Repository documentation, guides, FAQ, and visual assets
│   └── assets/               # Original SVG/GIF branding and workflow illustrations
├── .github/                  # Issue templates, PR template, and CI validation workflow
├── CHANGELOG.md              # Release history (v1.1.0 -> v1.8.0)
├── CONTRIBUTING.md           # How to contribute and report real-world findings
├── SECURITY.md               # Vulnerability reporting and skill security controls
└── LICENSE                   # MIT License
```

---

## FAQ

<details>
<summary><strong>Do I need to know programming?</strong></summary>

No. BuildMate is designed for beginners. It explains technical choices in plain English, offers concrete options when you say *"I don't know"*, and breaks work into small, reviewable steps.

</details>

<details>
<summary><strong>Is BuildMate free?</strong></summary>

Yes. BuildMate is open-source software released under the [MIT License](LICENSE). You only need access to an AI assistant or local model of your choice.

</details>

<details>
<summary><strong>Does it work with local AI?</strong></summary>

Yes. BuildMate includes `references/portable.md`, `scripts/bridge.py`, `scripts/adapt.py`, and `assets/Portable.txt` specifically for local models and custom UIs.

</details>

<details>
<summary><strong>Does it train my AI model?</strong></summary>

No. BuildMate supplies structured instructions and workflow rules at runtime; it never modifies or trains model weights.

</details>

<details>
<summary><strong>Can it build an entire application?</strong></summary>

It can guide you from an initial idea through planning, building, testing, and delivery. Whether the AI can write and run code directly depends on your AI host's file and execution permissions.

</details>

<details>
<summary><strong>Does it require internet?</strong></summary>

BuildMate's skill files, templates, and Python validation/helper scripts run 100% offline. Internet is only needed if your chosen AI model or project dependencies require it.

</details>

<details>
<summary><strong>Can I continue a project in another conversation?</strong></summary>

Yes. When project memory is enabled, BuildMate saves `PROJECT.md`, `PLAN.md`, `PROGRESS.md`, `TECHNICAL.md`, and `HANDOFF.md` in your project folder so you can resume cleanly in a new chat using `references/resume.md`.

</details>

<details>
<summary><strong>What happens when the AI fails three times?</strong></summary>

BuildMate's three-attempt limit stops the retry loop, summarizes what was tried and what failed, and asks you how to proceed rather than burning tokens or breaking more files.

</details>

For more answers, see [docs/FAQ.md](docs/FAQ.md).

---

## Real-World Feedback

BuildMate improves through real projects. If Bolt missed a requirement, got stuck on a host quirk, or saved you from a 47-file detour, we want to hear about it:

- **Report a Real-World Run:** Use the [Real-World Feedback](.github/ISSUE_TEMPLATE/real_world_feedback.yml) form to share what you built, which AI host you used, and what worked or felt confusing.
- **Report a Bug or Suggest an Improvement:** Open a [Bug Report](.github/ISSUE_TEMPLATE/bug_report.yml) or [Feature Request](.github/ISSUE_TEMPLATE/feature_request.yml).
- **Contribute Directly:** See [CONTRIBUTING.md](CONTRIBUTING.md) and our [Code of Conduct](CODE_OF_CONDUCT.md).

---

<div align="center">

<img src="docs/assets/mascot.svg" alt="Bolt — BuildMate Mascot" width="120" />

<p>
  <strong>Meet Bolt</strong> · <em>Built for people with big ideas, small budgets, and absolutely no interest in debugging at 3 AM.</em>
</p>

<p>
  Released under the <a href="LICENSE">MIT License</a> · Created by <a href="https://github.com/mrprdinesh810-bot">mrprdinesh810-bot</a>
</p>

</div>
