# Reusable runtime API (production pack v1.1)

These modules work from THIS library; they do not import the archived film or read its script/audio/cues. Install `requirements-production.txt`.

## Modules

| Module | Reuse |
|---|---|
| `models`, `animation` | Original V4 characters, static angles, smooth limbs, poses, walk contacts |
| `stage_primitives` | Flat shapes, bundled-font Bengali text-to-path, cup/kettle/table/portrait primitives |
| `environments` | `BUILD['E01'…'E27']()` returns named SVG layers; furniture, plants, Bangladesh objects |
| `story_props` | Doll, bag, glasses, chocolate, food tray, extracted sewing workstation |
| `performance_core` | World/contact transforms, sole shadows, blink timing and phone geometry |
| `dialogue_runtime` | Explicitly configured direct cues, one speaker's mouth, emotional arc, seated variants, camera-aware Bengali bubbles |
| `scripts/render_story.py` | JSON-driven new-story still/video renderer with original narration |

The drawing modules share mutable model/face state for the inherited rig patches. Use a separate Python process for separate render jobs or baseline regeneration; do not assume thread safety or mix old/new face installers in one process.

## Stages and props

```python
import sys
from pathlib import Path
sys.path.insert(0, 'src')
import environments as stages
import stage_primitives as shapes
layers = stages.BUILD['E27']()
Path('local').mkdir(exist_ok=True)
Path('local/stage.svg').write_text(shapes.svg(layers))
```

Layered exports: `assets/backgrounds/bangladesh-v3/layers/E##/`. Manifest lists native canvas, named removable objects and provisional contact/portrait guides. Previews with characters are scale fixtures, not solved blocking/physical approval. `E26` contains an explicit sleeping-child fixture; remove/replace for another story.

When composing multiple copies of a portrait/clipped SVG, call `stage_primitives.namespace_ids(fragment, unique_prefix)` on each copy to avoid duplicate clip IDs.

Objects are native vector geometry with documented `(0,0)` placement anchor and bounding viewBox in the prop manifest. To place a downloaded prop SVG's *children*, translate that native anchor; do not treat its tight viewBox top-left as a world-space wrist target. A portrait contains the Anwar identity—replace it for another story, never lip-sync it.

Remove story-specific named objects (`P03-anwar-portrait`, `P01-cracked-memory-cup`, etc.) before adding a new story's portrait/held object. Otherwise you can duplicate cups/photos unintentionally. Bengali shop lettering and memory props are not universal defaults.

## Dialogue configuration

```python
import dialogue_runtime as D
D.configure([
  {'dialogueId': 'NEW_D001', 'speaker': 'mitu', 'start': 1.0, 'end': 2.0,
   'pages': [{'text': 'আচ্ছা।', 'start': 1.0, 'end': 2.0}],
   'emotionArc': {'anticipation': 'thinking', 'delivery': 'affection', 'settle': 'thinking'},
   'visemes': [{'start': 1.1, 'end': 1.5, 'shape': 'open', 'openness': .6}]}
], pcm=None, sample_rate=24000)
```

The above is a **synthetic API example**, not alignment to any recording. Actual new-story times/visemes must be checked to its audio.

- Direct cue fields: `dialogueId`, known `speaker`, `start`, `end`, optional `pages`, `words`, `visemes`, `emotionArc`.
- Allowed mouth shapes: `closed`, `mbp`, `round`, `wide`, `ltd`, `open`; per-shape `openness` from 0–1. Gaps close the speaking mouth.
- Default: missing explicit visemes → no invented speaking shape. `allow_heuristic=True` explicitly opts into the old approximate word-letter/energy method; provide float PCM and word audio spans. This is NOT acoustic/phoneme alignment.
- A word heuristic word is `{'text': '…', 'audio': {'start': 1.0, 'end': 1.2}}`. A null audio span is unanchored. `words` order must follow source speech.
- Overlapping direct dialogue is rejected; resolve editorially rather than silently choosing one speaker.
- Do not put narration into the dialogue list. Only the active matching actor receives speech overrides; listeners keep their emotional mouth. Portraits must be static art.

`D.render_actor(name,t,x,g,k,pose,emotion_name=…,seed=…)` returns `(SVG fragment, face/talker metadata)`. `D.bubble(t,cast,camera,extra_faces)` returns `(bubble SVG, check)`; camera is `(centerX,centerY,zoom)` in the 1920×1080 stage. Supply portrait/other face boxes in `extra_faces`. It throws when no face-safe bubble/tail placement is found. This is not a complete hands/prop collision test.

For archive parity there are chair/floor special cases in the renderer; Amena's floor sari is bespoke, not a general seated-body API.

## Rebuild and checks

```bash
python scripts/export_stage_prop_pack.py
python scripts/validate_library.py
python scripts/validate_production_pack.py
python scripts/render_story.py --at 1.5 --output local/example.png
python scripts/render_story.py --at 5.5 --output local/example.svg
```

The eight-second starter has NO narration by design. To render a silent mechanics demo only:

```bash
python scripts/render_story.py --render --silent-demo --output local/synthetic-demo.mp4
```

For a real film, create a new production repo, replace the plan with its complete frame timeline/characters/cues/actions and set `audio` to its PCM16 mono WAV. Then use `--render` WITHOUT `--silent-demo`. The renderer checks audio duration against the timeline, uses H.264 CRF18 1080p24 and muxes the original audio once. Its receipt remains a review export until genuine listening/artistic review. It is a starter renderer, not a full editor or auto-story director.
