# New-story starter (not another episode of the film)

This eight-second plan demonstrates the API: two known character IDs, a neutralized veranda stage, keyed body poses, only the current direct speaker talking and Bengali bubbles. Its words/timings/visemes are **synthetic mechanics examples, NOT audio alignment**. No voice recording is included.

1. Create a new public production repo and pin this library version.
2. Copy/adapt this plan; provide your NEW original narration WAV via `audio` (relative to the plan), exact script, speaker map and continuity ledger. Do not reuse the archived film story/audio.
3. Set contiguous scene frame ranges spanning the audio, measured cue/page/viseme boundaries, cast, actions, props, portrait exclusions and camera. Read the runtime API and production rules.
4. Render/inspect stills and motion before a full export. Review the difficult contacts and full spoken audio.

From library root:

```bash
python -m pip install -r requirements-production.txt
python scripts/render_story.py --plan examples/new-story-template/scene-plan.json --at 1.5 --output local/new-story.png
python scripts/render_story.py --plan examples/new-story-template/scene-plan.json --at 5.5 --output local/new-story.svg
```

Real movie: `python scripts/render_story.py --plan YOUR_PLAN.json --render --output local/new-film-review.mp4`. This refuses missing narration. `--silent-demo` is an explicit exception only for a labelled silent mechanics test, not a real film export.

All positions are 1920×1080 stage coordinates. Native adult ground landmark 569; child transformed landmark 474.5. Do not guess wrist positions from portrait bounding boxes. Starter renderer supports pose keys, walk-footplant roots, world-space contact targets, selected props, steam, face exclusions and fixed crop/zoom. More complex cloth/camera/body turns require additional implementation and review.
