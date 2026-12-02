# Action recipes and source map

These are construction recipes, not automatically approved shot solutions. Use the new story's audio timing and inspect contacts at full scene scale.

| Action | Reusable source/API | Implementation rule / caution |
|---|---|---|
| Rest/listen/react | `animation.POSES`, `posekeys`, `dialogue_runtime.render_actor` | Keep listener silent. Direct gaze, expression, shoulder weight, purposeful pose change and settle. Avoid endless generic handwaves. |
| Natural blink | `performance_core.blinklevel`, runtime `blink(t,seed)` | Independent per actor, irregular windows. Check eyelids; no simultaneous group blinks by default. |
| Walk with planted stance | `animation.footcycle`, new plan `cast[].walk` | Root and footcycle use the SAME root function/window. Check world-space stance, leg curvature and sole shadows. Side/back walking is not solved by switching only head view. |
| Reach/hold/release | `performance_core.target_pose`, `world`, `animation.inv_hand` | Author a world-space target; derive the wrist and prop placement from it, not two unrelated curves. Anticipate before extending; release visibly. |
| Phone call | `performance_core.phone`, `target_pose`; original snapshot `phone_actor` | Phone must follow hand. Only the directly quoted caller shown on screen moves speaking mouth; listening passage remains silent. |
| Cup handoff | `stage_primitives.cup`, contact target helpers; original snapshot sequence 03/07 | Shared cup anchor, two wrist offsets, ownership handover, release, no duplicated shelf cup. Inspect handle/palm silhouettes. |
| Seated chair dialogue | runtime `seated=True` | Match hip/seat, feet and ground landmark. Chair placement, scale and shadows still need review. Sari shape is bespoke. |
| Amena floor sit | runtime `seated='floor'` for Amena only | Special sari/leg replacement, not a universal floor-seated rig. Do not apply unchanged to Mitu/others. |
| Hold child / embrace | original snapshot sequence 05, NOT a general reusable solved action | Rebuild adult/child grips, torso support, leg clearance and lift weight for the shot. A nearby standing child with arms reaching is not a genuine lift. |
| Sari/pallu adjustment | original snapshot sequence 07 + known issues | Bespoke approximation, not cloth simulation. Two-hand grip, visible folds, plausible arm reach, head/face safety and body contact must be improved/reviewed. |
| Food / doll / bag / glasses | `story_props`, prop manifest | Follow hand until placed. Never cut between floor and tabletop height accidentally. Preserve gift/ownership chronology. |
| Direct speech | `dialogue_runtime.configure`, `render_actor` | Checked one-speaker cues, explicit visemes preferred. Heuristic is disabled by default; no narration mouths or talking portraits. |
| Bengali bubble/page/tail | runtime `bubble`, `wrap`, `measure` | Exact spoken text, word-boundary pages, camera crop and ALL faces. Extend hand/prop exclusions or reframe after face-safe test; don't assume complete occlusion safety. |
| Tea steam | new plan `steam`, `scripts/render_story.py` | Low opacity, small upward drift at an actual fresh tea cup; not from a displayed old memory cup. |
| Sunlight particles | original snapshot `film_late_stage.Stage.finish` / sequence 01 layer | Sparse, restrained, motivated by window light. Not an acceptable replacement for acting. |
| Rain / ground rings | original snapshot sequence 02 `rain` | Background weather, low-distraction direction/pace. Do not obscure foreground faces/bubbles. |
| Final assembly | original snapshot `assemble_film_review.py` | Exact frame coverage, mute/discard segment audio, use original narration ONCE, full decode/audio tests; keep final artistic flags honest. |

## Examples to inspect

- [Existing 60-second body-acting showreel](../reference/showreels/Character_Acting_Showreel_V4_60s_1080p.mp4).
- [Eight-second synthetic speaker/bubble mechanics demo](../reference/showreels/new-story-runtime/Synthetic_Dialogue_Bubble_Runtime_8s.mp4). Silent by design; illustrative visemes, not an aligned real recording.
- [New-story JSON plan](../examples/new-story-template/scene-plan.json).
- [Full historical film + editable source](../examples/film-maa-chair/README.md), labelled known-flawed reference rather than an animation-quality target.

For new reusable solved actions, add a neutral named module/recipe and a small visual/contact test rather than copying a whole old film scene with its timestamps and story assumptions.
