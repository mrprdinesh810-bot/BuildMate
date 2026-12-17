# Scanner setup
Use a trusted isolated environment outside candidate folders. Verify the NVIDIA source at https://github.com/NVIDIA/SkillSpector and review dependencies before installing with permission. Tested CLI version 2.14.0. Use a dedicated environment with skillspector on its trusted PATH. Check skillspector --version. Avoid project-local executables. Disable outbound access for private scans. Static mode disables model calls but dependency checks can still use network. Report incomplete checks and keep blocked.
From a trusted directory with an isolated, read-only candidate, use a new private report path outside it. Reject links, special files and unreadable content. Replace example paths with absolute paths.
Before scanning run python /trusted/buildmate/scripts/scan_skill.py --digest /isolated/candidate and retain the digest in trusted context. Use Python 3.11+.
1. Run skillspector scan /isolated/candidate --no-llm --format json --output /trusted/fresh.json
2. Only on a successful exit run python /trusted/buildmate/scripts/scan_skill.py /trusted/fresh.json /isolated/candidate DIGEST_FROM_BEFORE_SCAN
3. Require both exits to be zero. Never use a supplied or old report. Verify revision and inventory again. Review results locally before requesting activation.
Repeat validation immediately before activation. Keep inputs immutable throughout. A digest checks content stability only. It cannot authenticate an untrusted report.
