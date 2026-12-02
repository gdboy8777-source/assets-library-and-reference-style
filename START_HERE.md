# Start here · নতুন AI agent-এর জন্য

## এই repo কী?

একই original flat cartoon style-এ নতুন বাংলা গল্পের ভিডিও বানানোর reusable library। Character, stage/background, props, acting, dialogue mouth gating, Bengali speech bubble এবং একটি পুরো film-এর editable source এক জায়গায় আছে।

**Style বজায় রাখবে; আগের ভিডিওর ভুল বজায় রাখবে না।** Owner বলেছেন প্রথম film-এ অনেক ভুল আছে, কিন্তু সেটিই YouTube-এ দেবেন। তাই full video হলো reference/case study, “perfect approved animation” নয়।

## পাঁচ মিনিটে বুঝে নাও

1. [AI instructions / AGENTS.md](AGENTS.md): উদ্দেশ্য, authority, কাজের নিয়ম।
2. [Character style](docs/STYLE_GUIDE.md): neck নেই, identity আলাদা, rounded silhouette, black pupils, uniform flat drawing।
3. [সব stage—characters সহ](reference/stages/Stage_Atlas_With_Cast.jpg) এবং [object atlas](reference/stages/Prop_Atlas.jpg)।
4. [Animation API](docs/ANIMATION.md), [new reusable runtime](docs/REUSABLE_RUNTIME.md), [production rules](docs/PRODUCTION_RULES.md)।
5. [Known mistakes/limitations](docs/KNOWN_ISSUES.md)—এগুলো নতুন গল্পে কপি করা যাবে না।
6. [Full film + editable source](examples/film-maa-chair/README.md)—কাজ করা implementation দেখতে।
7. [New-story template](examples/new-story-template/README.md)—নতুন কাজ শুরু করতে।

## কী কোথায়

| প্রয়োজন | জায়গা |
|---|---|
| Locked V4 characters, 768 model SVGs, 80 acting poses | `assets/characters/baseline-v4/` |
| Character PDFs/turnarounds/expressions | `reference/character-sheets/` |
| 27 film-used stage variants, 15 location families | `assets/backgrounds/bangladesh-v3/` |
| Background/midground/foreground exports + anchors | stage `layers/` + `manifest.json` |
| 33 reusable prop SVGs, native origin and bounds | `assets/props/bangladesh-v1/` |
| Rebuildable backgrounds/props | `src/environments.py`, `stage_primitives.py`, `story_props.py` |
| Rubber limbs, pose blending, walk feet | `src/animation.py` |
| Blink/contact transforms | `src/performance_core.py` |
| Speaker-only mouths and camera-aware Bengali bubbles | `src/dialogue_runtime.py` |
| Data-driven NEW-story renderer | `scripts/render_story.py` |
| New scene/audio/cue schema + example | `examples/new-story-template/` |
| Full 15m47.83s video (known-flawed reference) | `reference/films/maa-chair/` |
| Original narration, script, storyboard, code, timing data | `examples/film-maa-chair/source/` |
| Source/video hashes and production origin | `examples/film-maa-chair/source_snapshot.json` |
| Machine-readable entrypoint | `library_manifest.json` + `catalog.json` |

## নতুন গল্প কীভাবে শুরু করবে?

নতুন film repo তৈরি করো, এই library-র tag/commit pin করো। Template-এর demo dialogue, timing, চরিত্রের role, shop name/portrait, staging এবং audio **নতুন গল্প অনুযায়ী বদলাও**। নতুন audio শুনে timing align করো; পুরোনো film-এর cue/time copy করো না। একই drawing/acting rules ব্যবহার করো, একই story facts নয়।

Raw example Python SVG/FFmpeg-এ animation render করে। Remotion-এর TypeScript অংশ assembly scaffold, fully ported character rig নয়। নিজের agent-কে এ কথা স্পষ্ট বলবে; Remotion composition আছে বলে Python rig-কে React rig বলবে না।
