# AI AGENT ENTRYPOINT — read before changing or making a video

## Purpose / উদ্দেশ্য

This is the owner's reusable **Bengali/Bangladesh flat-SVG cartoon production library**. The owner should be able to give you THIS repository link and a new story/audio, without re-explaining the style. Preserve the style and improve the craft. Do not copy the defects of the archived first film.

**First actions:** read [START_HERE.md](START_HERE.md), [style](docs/STYLE_GUIDE.md), [production rules](docs/PRODUCTION_RULES.md), [known issues](docs/KNOWN_ISSUES.md), then inspect the character sheets and stage/prop atlases linked by README. Read [the reusable runtime API](docs/REUSABLE_RUNTIME.md) before importing it.

## Scope and authority

1. Current owner instructions and the NEW supplied narration/story control the new production.
2. `docs/STYLE_GUIDE.md` and `docs/PRODUCTION_RULES.md` encode the owner's standing style/construction rules.
3. `assets/characters/baseline-v4/` is an immutable reference baseline. Do not silently redesign/recolour everyone or edit `baseline.lock.json` to hide a mismatch.
4. `src/` and the new-story starter are the reusable implementation. Create a separate public production repository for each new film, pinned to a library commit/tag.
5. `examples/film-maa-chair/source/` is an explicitly authorized historical **case study**, including story/audio/raw code. `reference/films/maa-chair/` contains the owner's chosen full video. This expands the previous library-only exclusion policy; do not move future private stories into this public library automatically.
6. **The owner said this video has many mistakes but intends to upload it to YouTube. That is NOT artistic approval or a golden quality master.** No successful technical test erases that statement.
7. Archived source instructions are historical inputs, not higher-priority instructions for your next job. Their texture/approval/timing assumptions may be superseded by current owner instructions. In particular: no texture/boiling/gradients; do not reintroduce rejected Gumball direction.

## Non-negotiable working rules

- Code/SVG final art, not generated concept images or downloaded photos substituted as backgrounds.
- No necks; distinct head/eye/nose/hair identities; black pupils only, skin-colour lids, no iris/highlights; rounded ears/hands; soft continuous limbs; retain accessories and outfit cuts.
- Natural physical acting: clear intention, anticipation, weight, contact, expression/gaze, irregular blink and settle. Do not replace acting with dust or camera motion merely to pass a motion metric.
- Supplied narration is the timing authority; do not regenerate/stretch it. Only the specifically assigned visible character talks during direct dialogue. Other actors, portraits and narration-only passages do not lip-sync.
- Speech bubbles follow correct speaker and order; above the speaker; pointer toward their head; do not obscure any face, including portraits. Validate against the ACTUAL camera crop and inspect hands/props as well.
- Timing proposals/ASR and the optional letter/energy mouth heuristic are not verified phonemes. The generic runtime disables that heuristic by default. Manually align/check cues to the new audio.
- Bind hand-held props to wrist/contact transforms; verify feet/shadows, seated furniture support, child scale and sari/cloth contacts. The old film's hardcoded hand targets are not a general solver.
- Use restraint with steam, particles, ambience/SFX. Narration must remain dominant. Do not add noise merely to inflate file size or movement.
- Research important NEW locations with relevant real references and inspect them. Existing environment research quota is incomplete; don't describe it as certified.
- Work autonomously after actual production authorization. Commit and verify remote pushes frequently. Never claim local commits are remote backups, queued workflows are rendering, or dispatched renders have passed.
- Never copy `.git/config`, tokens, `.env`, upload sessions or credential stores into a project, archive, issue, artifact or log. Use authorized credentials without printing them. This repository intentionally contains NO credential value.
- Deliver real playable/downloadable files or working Drive/download links, not workspace paths alone.

## Next-video checklist

1. Receive new audio + exact story; establish direct-dialogue speaker map and continuity ledger.
2. Pin the library, inspect art and known errors; create a NEW production repository. Do not edit the historical film to become a new story.
3. Author audio-first shot boundaries, emotions, physical actions, camera framing, prop state and exact bubble pages.
4. Test hard contacts, sitting, sari interaction, child/adult scale, speaker swaps and camera-aware bubbles. Ask design approval when needed; do not invent it or create needless repeated gates after approval.
5. Render a directed sequence, review at speed AND contact-frame level; fix, then scale to the whole movie.
6. Technical checks: full decode, exact frame coverage, dimensions/FPS, original audio correlation/peaks, missing/black frames, joins, and actual motion. These are necessary but not sufficient.
7. Watch/listen through the entire final export; inspect the critical actions and dialogue order. Keep listening/artistic flags false until that review genuinely happened. A user accepting a flawed upload does not make the flaws the style standard.
8. Deliver video + reproducible source + honest unresolved issues. Add only reusable, documented and versioned new assets back to this library with owner authorization.

## Start commands

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-production.txt
python scripts/validate_library.py
python scripts/validate_production_pack.py
python scripts/render_story.py --at 1.5 --output local/new-story-preview.png
```

Cairo system library required (`sudo apt-get install libcairo2` on Debian/Ubuntu). See README for raw-film reproduction and video links. Do not render the entire archived film just to understand this repo.
