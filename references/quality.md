# Quality
Select only matching risks. Check final output independently against agreed examples and unseen cases. Use review for human checks.
## data
Use exact units. Validate shape and dates, equality, bad headers, recovery, real duplicates vs reimport, long lists and rapid undo. Edit one item while changing another. Check identity and totals.
## ui
Check keyboard, real narrow viewport, contrast, translation, empty/error states, reduced motion and working actions.
## game
Play win, lose, restart and branching paths. Measure frame pacing and latency. Check controls, physics and real multiplayer where applicable.
## hardware
Verify power, tolerances, isolation, safe shutdown and device evidence. Require expert review for hazardous operations.
## automation
Test repeats, rollback, permission denial, concurrency, expiry and restart.
## media
Use film for video. Check output format, composition, clipping, speech and music, rights and human review as relevant.
## review
Provide one local review sheet with file, steps, expected outcomes, limits and verdict. Never transmit feedback without permission.
## desktop
Verify actual UI readiness, local data, restart, keyboard, scaling, contrast and cancellation under load. Inspect real screenshots and compare against approved reference. Measure the full process tree.
## recovery
Use disposable copies. Interrupt at critical writes, restart, verify journal, original names, hashes, conflicts and undo. Test stale preview and concurrent changes. Separate simulated process loss from real power loss.
## performance
Freeze device, workload, units, repetitions and pass rule. Repeat timing-sensitive checks at least three times under comparable conditions. Record each sample, median, worst and threshold. No averaging away a hard failure. Distinguish launcher, child and full app memory.
## ai
Compare held-out examples, baseline, latency, peak memory, accuracy, failures and realistic device inputs.
## details
- Site/UI: test keyboard, reduced motion, smallest width, contrast and final contact/content. Sample identities cannot pass real contact.
- App/extension: test installed build, permissions denied and granted, persistence and background/restart on target. Identify mocks.
- Game: define local vs online, test inputs, complete win/lose/replay, collisions and frame pacing. Human review for feel.
- Media: check actual export against timeline, end timestamps plus packet durations and sync. Check transitions, motion, readability and listening. For 3D inspect materials, geometry and collision in target engine.
- Speech/ML: compare a baseline with alternatives on the same held-out set. Log word errors, false activations, latency and hardware. Synthetic samples alone cannot prove live accuracy. Never constrain open dictation to known answers.
- Automation/backend: check least privilege, repeat, interruption, rollback, session expiry and concurrent requests in isolation.
- Research: reproduce baseline, vary inputs and seeds, record negative results and restrict claims to tested conditions.
- Story: traverse all branches, restart, test continuity. Ask a reader to judge emotion.
Human review: one local review sheet listing task, exact file to open, steps, expected result, evidence, limitations and verdict/notes. Offer offline export. Don't send feedback externally without permission.
