# Reusable animation reference

## Layers

- `src/models.py`: native-angle heads, static garment contours, hands, feet, body fragments, palette/cast.
- `src/audited_face_v4.py`: 36 expression constructions, native profile/three-quarter geometry.
- `src/hair_construction_v4.py`: connected hair, caps, braid/ponytail/pigtail variants.
- `src/animation.py`: smooth quadratic spline rig, pose blending, timed expressions, walk feet, contact transforms and example scenes.
- `scripts/render_showreel.py`: demo staging, captions, original generated score and H264/AAC export. This is **not** a film timeline.

The animation module extends audited facial drawings with optional blink/gaze controls and installs that function in the model module. This is a deliberate implementation detail; import `animation` before generating dynamic heads.

## Minimal still / pose

```python
import sys
sys.path.insert(0, 'src')
from animation import actor, POSES, doc
from pathlib import Path

svg = doc(actor('mitu', t=1, x=220, ground=620, scale=1,
                poses=POSES['wave'], emotion='joy', nod=-5))
Path('local').mkdir(exist_ok=True)
Path('local/wave.svg').write_text(svg)
```

Pose controls: `rest`, `open`, `wave`, `welcome`, `shrug`, `point`, `startle`, `cross`, `heart`, `think`, `apology`. See `examples/pose_presets.json` for editable coordinates. Each arm is `(bend_control_landmark, wrist, hand_kind, hand_angle_degrees)`. Hand kinds include `rest`, `open`, `point`, `hold`.

`actor()` returns an SVG fragment. Important controls:

- `n, t, x, ground, scale`: character ID, local seconds, root placement and scale.
- `poses, emotion, lean, nod`: arms, facial drawing, body rotation and head rotation in degrees.
- `bodydy, feet, kneebend, rootlift`: body offset, local feet, bend exaggeration and world lift.
- `view, isblink, look`: head view, blink override and pupil offset.
- `ident`: distinct suffix when the same character appears more than once in one SVG. The rig namespaces clipping IDs.

The dynamic torso is frontal. `view` changes the **head**, not a fully rotated animated body. Use `models.fragment()` for static full-body angle drawings. Do not claim a full dynamic turnaround rig.

`posekeys(t, [(0,'rest'), (1,'think')])` smoothly blends arm poses with eased interpolation. `expression(t, [(0,'neutral'), (1,'curious')])` selects held facial drawings; it is not a continuous facial morph. `blink()` offers timed blinks; `footcycle()` computes stance feet in world space. `inv_hand()` converts a world-space contact target to actor-local coordinates. These helpers require checking at your scene scale.

## Demo timings

| Seconds | Example |
|---|---|
| 0–10 | Mitu walk, curiosity, surprise, relief, wave |
| 10–20 | Amena/Mitu cup handoff |
| 20–30 | Anwar explains; Karim listens/thinks/laughs |
| 30–40 | Rakib/Mahbub disagreement and reconciliation |
| 40–50 | Shiuli/Piu question, shrug, jump/landing |
| 50–58.2 | Child Mitu/Rakib playful steps/reactions |
| 58.2–60 | All-ten wave finale |

Run `python scripts/render_showreel.py` to regenerate the standalone library reel. Output is 1920×1080, 24fps, 1440 frames, 60 seconds. The script synthesizes a soft original demonstration score; no narration or phoneme lip-sync is included.

## Motion limits

Reference poses are starting points, not a universal action library. Check support leg, skating, intersecting pants, palms passing through props, eyelid drawing switches, shoulder seams and oversized spline curvature. Brief three-quarter head changes are keyed switches, not smooth turns. Sitting, complex cloth, phoneme shapes and back/side walking need additional rigs and review.
