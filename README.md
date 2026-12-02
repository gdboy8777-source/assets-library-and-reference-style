# Assets Library and Reference Style

**Independent reusable character, animation and visual-style library.**

Public repository: https://github.com/gdboy8777-source/assets-library-and-reference-style

Baseline: [`v1.0.0-baseline`](https://github.com/gdboy8777-source/assets-library-and-reference-style/tree/v1.0.0-baseline) · initial asset commit `55c97f8`.

বাংলা: পরের ভিডিওগুলোতে একই character design, expressions, rubber-bend movement এবং flat SVG style দ্রুত ব্যবহার করার baseline। এটি কোনো film-production repository নয়। নতুন চরিত্র, background ও prop পরে এখানে যোগ হবে।

![Baseline cast and turnarounds](reference/character-sheets/Baseline_Cast_Turnarounds.png)

## Start here

- [Complete character sheets — 73 pages](reference/character-sheets/Complete_Character_Model_Pack_V4.pdf)
- [Four-view turnarounds](reference/character-sheets/Turnarounds_And_Continuity_V4.pdf)
- [36 expressions per character, front and profile](reference/character-sheets/All_Cast_36_Expressions_Front_Side_V4.pdf)
- [Current-wardrobe physical acting sheets — 10 pages](reference/character-sheets/Physical_Acting_Baseline_V4.pdf)
- [60-second 1080p acting showreel](reference/showreels/Character_Acting_Showreel_V4_60s_1080p.mp4)
- [Showreel contact sheet](reference/showreels/Showreel_Contact_Sheet.jpg)
- [Style rules](docs/STYLE_GUIDE.md) · [Animation API](docs/ANIMATION.md) · [Add assets](docs/ADDING_ASSETS.md)
- [Asset catalog](catalog.json) · [Baseline lock](baseline.lock.json) · [QA and limitations](docs/QA.md)

## Included baseline

10 designs: Mitu, Amena, Anwar, Karim, Rakib, Mahbub, Shiuli, Piu, child Mitu and child Rakib. The existing character identities, distinct hair, wardrobe cuts and face construction are the reference baseline.

- 768 editable model SVGs: 40 neutral turnaround views, 720 expression drawings, 8 sari palette variants.
- 80 additional current-wardrobe acting-pose SVGs.
- Reusable spline arms/legs, hand presets, expression timing, blinking, gaze, head/body lean, walk-footplant logic, cup-contact helpers and six example acting sequences.
- Native front / three-quarter / profile / back character construction; expression sheets cover front/profile.
- Self-contained Python source and bundled licensed fonts. No dependency on another production repository.

The static V4 model baseline passed its structural/render audit. The first motion reel received positive user feedback; it remains a procedural motion reference, not a guarantee of production-ready natural acting, cloth simulation or phoneme lip-sync.

## Folder map

```text
assets/
  characters/baseline-v4/  # locked source SVGs, manifests, acting poses
  characters/new/          # add future characters here
  backgrounds/             # future reusable environments
  props/                   # future reusable objects
  fonts/                   # fonts and their licenses
src/                       # standalone character geometry and animation rig
scripts/                   # rendering, pose sheets, validation
examples/                  # pose/timing presets and minimal examples
reference/
  character-sheets/        # PDFs and previews
  showreels/               # 60-second video, contact sheet
  audit/                   # static audit evidence, not project production data
docs/                      # style, reuse, contribution, QA and rights notes
```

Background/prop directories are **extension slots**, not a claim that a production background library already exists. The showreel cup and simple demo-stage shapes live in the renderer source and can be extracted when needed.

## Quick start

Python 3.10+ recommended. CairoSVG requires Cairo system libraries (`sudo apt-get install libcairo2` on Debian/Ubuntu). All commands below run from this repository root.

```bash
python -m venv .venv
# Linux/macOS
source .venv/bin/activate
# Windows instead: .venv\Scripts\activate
python -m pip install -r requirements.txt
python scripts/validate_library.py
python scripts/render_character.py --character mitu --view profile --expression curious --output local/mitu.svg
python scripts/export_acting_sheets.py
python scripts/render_showreel.py
```

The full showreel render writes 1440 frames to an H264/AAC encoder; allow a few minutes. `imageio-ffmpeg` supplies the encoder binary. All fonts used by the renderer are bundled. PNG/PDF previews are exports; editable SVG/Python is the source of truth.

## Reuse in the next video

Pin `v1.0.0-baseline` (or its commit) rather than a moving branch. Copy only the required assets into a separate video-production repository, or add this library as a Git submodule. Keep the next video's script, storyboard, narration, shot list and final film exports **outside this library**. Never replace a locked base with a one-shot costume/pose change; add a named variant or new version.

## What is deliberately excluded

No current film script, storyboard, narration audio/transcript, film shot timeline, original film clip, external-reference clone, rejected design explorations, credentials, personal uploads or production `.git` history. Demo acting timings and original soft demo music are library examples, not a film script/narration.

## Rights and publication

Public visibility is intended; it does **not** itself grant an open-source or public-domain license. See [RIGHTS.md](RIGHTS.md). No license for unrestricted third-party reuse has been selected on the owner's behalf. Font licenses remain in `assets/fonts/`.
