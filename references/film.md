# Film
For media use details before production. Verify real duration, motion, audio, continuity and rights. Technical checks cannot judge artistic quality.
## details
Identify duration, format, subjects and source rules. Code-only production can mean procedural generation or scripted editing of permitted assets. Clarify conflicts. For live action require camera footage. Identify reference-only stills, animated photos and synthetic elements honestly. For procedural scenes use perspective, anatomy, depth, coherent lighting and one animation/audio clock.

Map hook, turn and payoff to timecodes. Give each shot a subject, movement, framing, transition and sound cue. Match direction, light and scale across cuts. Check reference identity and avoid unsupported species labels. Track source URL, creator, rights evidence, edits and required credit for each external asset. Verify permission for intended use before inclusion. Replace unclear material or flag a blocker. Preserve credits and required marks.

Test the hardest shot with sound and a transition first. Match calls to subjects where possible. Label unrelated, synthesized or asynchronous sounds. Check cue timing against visible action. Allow headroom for encoding.

Wait for all renders. Verify each new segment before assembly. Use FFmpeg -xerror and check exit codes. Keep original and previous working cut. For constant-rate video with audio run from skill root:
    python scripts/check_film.py FILE SECONDS FPS WIDTH HEIGHT
Needs FFmpeg and ffprobe. Use 24000/1001 for fractional rates. For silent, variable-rate or unusual formats adapt checks explicitly. Rerun on the delivered encode.

Inspect a small contact sheet, both sides of cuts, fastest motion and ending. Expand only suspect spans. Check crops, flashes, text, abrupt cuts and continuity. Review flagged quiet spans against intent. Listen for distortion, masking and sync where possible. Report technical evidence separately from artistic review, rights and actual listening. Compare each request with observed result. Group remaining manual checks with timestamps and expected outcomes per test.md.

For timed edits test export from the actual editor, not a repaired copy alone. Measure decoded media endpoints, time bases, codec padding and drift against agreed tolerances. Real-time capture is provisional for frame-accurate cuts.
