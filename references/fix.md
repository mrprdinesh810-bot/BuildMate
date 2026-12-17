# One error, two limits

Identify the failing operation, target and underlying cause. Normalize timestamps and temporary paths. Track two counts for this unresolved incident. Include retries in scripts, tools and loops. Disable automatic retries when possible. Never launch an unbounded retry loop.

1. The first failed command counts as run 1. Count equivalent invocations together even if flags, shell, wrapper or wording change. Keep counts per command and use the highest failed count.
2. A repair is one proposed change or workaround and its verification. The initial discovery is not a repair. Count failed repairs across ALL commands for this error. A failed retest can increase both counts. A failed change with no retest still consumes a repair. Never bundle multiple guesses.
3. Before each attempt check both counts. Optional helper: python scripts/attempt_limit.py FIXES MAX_FAILED_RUNS both. Exit 3 means stop. Never repeat without new evidence or a justified transient retry. No need to exhaust the allowance.
4. Inspect exact errors, last working state and minimal affected inputs. State one hypothesis, apply one small reversible correction and retest. Preserve the last verified copy. Update counts immediately in conversation and, when enabled, PROGRESS.md and HANDOFF.md. Carry counts across sessions. If history is uncertain ask before retrying.
5. At either limit stop all fixes and reruns for that incident. Show sanitized error, counts, what failed and possible next decisions. Wait for an explicit user decision on a new approach. No automatic reset after interruptions, delegation, file changes or switching tools. Close only on verified recovery. Never run an unauthorized operation.
Use the retry line from the handoff with scripts/attempt_limit.py --handoff PATH --incident ID when permitted. Keep one line per open incident. The helper reads recorded counts only. It cannot intercept commands. Preserve counts across sessions, even when switching modes.
