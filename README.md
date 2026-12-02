# Bengali Cartoon Assets & Production Library

**একই original flat cartoon style-এ নতুন গল্পের ভিডিও বানানোর জন্য—characters, stage/backgrounds, props, animation, speech bubbles, rules এবং একটি পুরো film-এর editable source।**

Public library: https://github.com/gdboy8777-source/assets-library-and-reference-style

> **AI agent? [Read AGENTS.md first](AGENTS.md), then [START_HERE.md](START_HERE.md).** Preserve the visual identity, not the mistakes. The owner said the first film has many errors but will upload that version to YouTube. It is a reference/case study, **not a golden quality master**.

## Start / কী দরকার?

| Want to… | Open this |
|---|---|
| Understand purpose, rules and workflow immediately | **[AI instructions](AGENTS.md)** · **[বাংলা introduction](START_HERE.md)** |
| Match the drawing style | [Style guide](docs/STYLE_GUIDE.md) · [Character model pack, 73-page PDF](reference/character-sheets/Complete_Character_Model_Pack_V4.pdf) |
| Browse all environments with characters | **[Stage atlas](reference/stages/Stage_Atlas_With_Cast.jpg)** · [Editable SVGs + layers/anchors](assets/backgrounds/bangladesh-v3/) |
| Browse objects | **[Prop atlas](reference/stages/Prop_Atlas.jpg)** · [33 prop SVGs + origin/bounds](assets/props/bangladesh-v1/) |
| Reuse acting, mouths and bubbles | [Animation API](docs/ANIMATION.md) · **[Reusable runtime/API](docs/REUSABLE_RUNTIME.md)** · [Action recipes](docs/ACTION_RECIPES.md) |
| Start a NEW story | **[New-story template](examples/new-story-template/)** · [Data-driven renderer](scripts/render_story.py) |
| Watch/download this whole film | **[Full film and raw/source guide](examples/film-maa-chair/README.md)** |
| Learn what NOT to repeat | **[Known issues](docs/KNOWN_ISSUES.md)** · **[Production rules](docs/PRODUCTION_RULES.md)** |
| Locate everything programmatically | [Library manifest](library_manifest.json) · [Asset catalog](catalog.json) |

## Visual index

### Locked character identity

![Original V4 cast and turnarounds](reference/character-sheets/Baseline_Cast_Turnarounds.png)

10 designs: Mitu, Amena, Anwar, Karim, Rakib, Mahbub, Shiuli, Piu, child Mitu and child Rakib. 768 editable character-model SVGs, 36 expressions front/profile, four-view masters, eight sari palette variants, plus 80 acting-pose SVGs. **Do not silently redesign the cast.**

[Turnaround PDF](reference/character-sheets/Turnarounds_And_Continuity_V4.pdf) · [Expressions PDF](reference/character-sheets/All_Cast_36_Expressions_Front_Side_V4.pdf) · [Acting PDF](reference/character-sheets/Physical_Acting_Baseline_V4.pdf) · [60-second acting showreel](reference/showreels/Character_Acting_Showreel_V4_60s_1080p.mp4)

### 27 stages / 15 location families

![Bangladesh stages with unchanged character scale fixtures](reference/stages/Stage_Atlas_With_Cast.jpg)

Kitchen, tin-house courtyard/veranda, childhood room, grocery/closed shop, rickshaw gate, hospital, urban living/night room, Dhaka room, rainy homestead, village lane, sewing room, wedding veranda, portrait/anniversary/final room, bazaar, frame shop and sleeping area. Includes native layer exports, named removable hero objects and provisional contact/portrait anchors.

These are film-used design references. Research quota, geography, physical staging and every contact are **not fully certified**. Character overlays are scale fixtures, not approved acting. Some sets contain the original portrait, cup or sleeping-child fixture—remove/replace for a different story.

### 33 props

![Reusable props](reference/stages/Prop_Atlas.jpg)

Service/cracked/blue cups, kettle, chairs, stool/table/shelf, storage/water/kitchen objects, plants, rickshaw, doll, food tray, bag, glasses, chocolate, sewing workstation and story-specific portrait variants. [Manifest](assets/props/bangladesh-v1/manifest.json) documents native origin, viewBox, source and status. The atlas shows the first 27; table/shelf/portrait/workstation SVGs are also included in the pack.

## Animation and dialogue included

- Smooth rubber-style spline arms/legs, oval hands, pose blending, gaze, lean/nod, walk-footplant and contact transforms.
- Independent irregular blinking and sole-contact shadows; special seated variants with documented limits.
- Configurable direct-dialogue speaker mapping and emotional arcs. **Only the assigned visible speaker talks; narration/listeners/portraits do not.**
- Bengali shaped text as vector paths; manageable bubble pages; head-directed tails; camera-crop-aware face/portrait avoidance.
- Explicit aligned viseme support. The old film's approximate letter/energy method is opt-in, **disabled by default**, and is not exact phoneme alignment.
- New-story still/review-video renderer with original-audio mux, pose keys, walking, world-space hand contacts, selected props and restrained steam.

[Eight-second synthetic mouth/bubble demo](reference/showreels/new-story-runtime/Synthetic_Dialogue_Bubble_Runtime_8s.mp4) (silent, illustrative timing—not a real aligned voice).

Do not mistake tiny breathing, particles or a passing motion metric for rich acting. See [rules](docs/PRODUCTION_RULES.md) and [known problems](docs/KNOWN_ISSUES.md).

## Full film + raw/source example

**[Maa-er Pashe Arekta Chair — video, original WAV, editable code/assets and reproduction guide](examples/film-maa-chair/README.md)**

[▶ Watch on Drive](https://drive.google.com/file/d/1nIB4k3QK2mdqezdR4PDnXarbKGGIpjlX/view) · [⬇ Download full MP4](https://raw.githubusercontent.com/gdboy8777-source/assets-library-and-reference-style/main/reference/films/maa-chair/Maa_er_Pashe_Arekta_Chair_Full_Review_1080p.mp4) · [Browse raw source](examples/film-maa-chair/source/) · [Source/video hashes](examples/film-maa-chair/source_snapshot.json)

15m47.83s · 1080p24 · 22,748 frames · 63.2 MB. Technically verified full-length production review, owner-selected for upload **despite known flaws**. Final listening/artistic/exact phoneme certification was not recorded. Preserve that distinction.

The raw project is Python/SVG/CairoSVG/FFmpeg animation plus a Remotion assembly scaffold—not a fictitious After Effects project or fully React-ported rig. Original audio/script/storyboard/timing evidence and a minimal pinned V4 runtime are included. No dependency on unavailable local folders or expired Actions artifacts is necessary to reproduce from source.

## Quick start

Python 3.13 is used by production-pack CI. Install Cairo system libraries (`sudo apt-get install libcairo2` on Debian/Ubuntu).

```bash
git clone https://github.com/gdboy8777-source/assets-library-and-reference-style.git
cd assets-library-and-reference-style
python -m venv .venv
source .venv/bin/activate
# Windows: .venv\Scripts\activate
python -m pip install -r requirements-production.txt
python scripts/validate_library.py
python scripts/validate_production_pack.py
python scripts/render_story.py --at 1.5 --output local/new-story-preview.png
```

For a real new film, pin a library tag/commit in a separate public production repo, provide the NEW audio/story, replace the synthetic demo plan and follow [the handoff](AGENTS.md). Do not copy the old film's story or timestamps into a new story. Never put credentials into source or archives.

## Layout

```text
AGENTS.md / START_HERE.md       AI handoff and human introduction
library_manifest.json         machine-readable entrypoint/read order
assets/characters/baseline-v4/ immutable original V4 art
assets/backgrounds/bangladesh-v3/ 27 SVG stages, layers + anchors
assets/props/bangladesh-v1/    33 SVG objects + native origin/bounds
assets/fonts/                 bundled fonts and licenses
src/                          standalone character/stage/prop/dialogue runtimes
scripts/                      render, export and validate tools
examples/new-story-template/  synthetic mechanics plan + new-film instructions
examples/film-maa-chair/      historical full source/audio + provenance
reference/character-sheets/  character PDF/image library
reference/stages/             cast/prop atlases and individual previews
reference/showreels/          standalone 60s acting reel
reference/films/maa-chair/    full known-flawed reference film
docs/                         style, workflow, API, limits, QA and rights
```

## Versions, publication and rights

- Original immutable character reference: [`v1.0.0-baseline`](https://github.com/gdboy8777-source/assets-library-and-reference-style/tree/v1.0.0-baseline), initial asset commit `55c97f8`. Its artwork/checksums are preserved.
- Production pack: `v1.1.0-production-pack` adds stage/props/runtime/new-story tooling and the **explicitly owner-authorized film/raw case-study exception** to the former library-only exclusion policy. New private productions are not automatically authorized for publication.
- Public visibility is intended; it does **not** itself grant unrestricted third-party/open-source/public-domain rights. No blanket license is invented. See [RIGHTS.md](RIGHTS.md); font licenses remain in `assets/fonts/`.
