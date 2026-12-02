# Production rules for the next film

Read with STYLE_GUIDE.md and AGENTS.md. Preserve the owner's chosen look; improve direction and execution.

## Picture and edit

- Default for this established style: 1920×1080, 16:9, 24 fps. Use one consistent frame grid and explicit half-open frame ranges `[from, until)`; don't stretch audio to fit pictures.
- Use an audio-first shot plan, not guessed equal-duration sentence blocks. Script is the semantic source; the original audio is the timing source. Document script/audio differences instead of silently rewriting.
- Every shot has a purpose, action/emotion progression and readable silhouette. Use motivated camera changes and shot sizes; avoid a whole film of the same frontal wide tableau.
- Keep Bangladesh-specific architecture, clothes, shops and domestic objects grounded in inspected references. Ten-to-thirty relevant references per important new location was the owner's requested research depth; the archived V3 quota remains incomplete. Repeated photos of one shoot are not independent research.

## Acting

- Use distinct expressive faces AND full-body acting. Natural gaze, asymmetrical listening, shoulder/torso weight, fingers, anticipation, ease, overshoot where appropriate and a settled hold.
- No angular hinge elbows/knees. Preserve soft spline limbs, oval palms/wrists, compact legs, grounded soles and model identities.
- Blinks must be irregular, brief and independently seeded per character. A natural blink/reaction is not a substitute for a real action.
- Keep contact shadows close to each sole. Do not attach the ground shadow to torso breathing. Seated actors need actual furniture support and appropriate foot/shadow controls; floor sitting is not a chair pose translated downward.
- Hands meet an explicit world-space target. Cup, phone, photo frame, doll and food tray follow the controlling hand until release. Do not animate independent object and wrist curves that drift apart.
- Cloth grips need two-hand target checks and a believable fold/cut/contact solution. The first film's sari-panel overlay is not a certified cloth solver.
- Do not solve a failed movement threshold by adding invisible noise, arbitrary shake, particles, extra blinks or continuous wobble. Inspect whether the scene actually communicates physical life.

## Dialogue and bubbles

1. Define ONLY direct-dialogue intervals, each with one speaker ID and verified order. Narration is not dialogue. Off-screen quotes need an editorial decision; don't animate a portrait or every visible actor.
2. Keep the listener's mouth in its expression pose, not a speaking cycle. A speaker's face emotion should evolve through anticipation/delivery/settle, while the listener reacts silently.
3. Word timestamps from ASR/DP are proposals until checked against actual audio. Letter classes and energy aren't phoneme alignment. Do not advertise exact lip-sync from the optional heuristic.
4. Bubble text preserves the exact spoken words. Use manageable word-boundary pages, Bengali shaping with bundled Noto font and no arbitrary equal-time splitting.
5. Bubble above the correct speaker, tail toward head. Avoid all visible faces AND portrait faces. Keep hands/props clear too; face-only geometry tests cannot prove prop safety.
6. Recompute against actual camera crop/zoom. Check near shot cuts, page boundaries, speaker changes, extreme poses and head turns, not just a midpoint.
7. Runtime currently permits one active direct speaker; resolve overlapping dialogue explicitly rather than silently dropping one voice. Static full-body angles are available, but dynamic body rotation is not a full turnaround rig.

## Sound and environment life

- Reuse the supplied voice recording unchanged. Never regenerate a voice without a new explicit request. Mux the source narration once across a final assembly to avoid AAC padding/voice gaps at segment joins.
- Narration stays louder than ambience/SFX/music. Use restrained effects only when motivated; tea steam for fresh tea, small sunlight dust near a window. Remove distracting or visually uncaused sounds.
- The full archived review uses the original narration at −1.364151 dB gain, not a new voice. That level is an example, not a compulsory loudness standard for new recordings.
- Flat SVG compresses well; file size is not a quality target. Raising bitrate does not improve staging, animation or lost detail. Inspect artifacts and source quality before changing export settings.

## Continuity

Maintain a ledger for character costume/age, prop identity/owner/location/state, camera geography, light direction, day/night and historical memories. Cut to an established placement only when the story permits it. Do not invent a transfer to hide an unresolved continuity issue.

For the archived film only: Anwar remains in the photo/old cracked cup; Karim is not a replacement. Blue sari wedding/final variant is the same garment; new blue cup differs from the old memory cup; doll appears after the gift; memorial garland appears only on anniversary. These story facts must NOT be carried into unrelated new stories.

## Quality and delivery

- Required technical checks: frame count/range, decode video AND audio, output size/FPS, no missing/black frames, audio duration, peaks/correlation to source, visible motion and all joins. Do not reduce a threshold to turn a red job green.
- Required artistic checks: watch/listen through full export, speaker order, readable expressions, pacing, visual variety, prop/hand/foot/cloth contact, seated support, appropriate depth/scale and bubble layout.
- Record what was checked, how and what remains. Keep `artisticReviewComplete` / listening / exact timing false until actually reviewed. Structural tests do not grant user approval.
- Source/raw deliverable includes the original audio, code, assets, version/dependency pins, timing/cast/continuity data, commands, hashes and known issues. MP4 alone is not editable raw source.
- Use the authorized production repo and real remote runners when available. Confirm actual remote SHA and workflow steps. Continue implementation after production authorization rather than stopping at every status update.
- Provide attachment/Drive/direct download that works, not a filesystem path or relative link alone.
