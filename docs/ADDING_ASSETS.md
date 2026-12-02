# Adding future assets without breaking the baseline

1. Choose a stable lowercase `kebab-case` ID. Keep per-character folders under `assets/characters/new/<id>/`; environments under `assets/backgrounds/<id>/`; objects under `assets/props/<id>/`.
2. Add editable SVGs/source, a compact PNG preview, `metadata.json` and a short README. Follow `examples/asset_metadata.template.json`.
3. Describe coordinate system, pivot/origin, ground and contact anchors, palette, layers, supported views/poses, rights/source, review status and known limits. Use `draft`, `reviewed` or `locked`; do not mark your own output user-approved without confirmation.
4. Add character front/profile/back/three-quarter models, expression references and movement tests before locking a new design. Keep variant costume IDs separate from base identity.
5. Run `python scripts/validate_library.py`. This checks the locked baseline and catalog; new assets also require visual/motion review, not just XML validity.
6. Register the asset in `catalog.json`, preserving every existing stable ID. Add preview links to README when useful.
7. Commit source and exports together with concise change notes. Use a new version/ID for incompatible geometry. Pin video productions to a tag/commit.

## Baseline policy

`assets/characters/baseline-v4/` is a reference lock. Do not edit it for a new shot or casually update its checksum file. Fixes must be deliberate, documented and reviewed; keep V4 available, add V5/new variant, and publish a new tag. `baseline.lock.json` records file hashes, not a legal license or artistic approval.

## Keep out

No film scripts, storyboards, narration, voice files, episode shot timelines, finished film exports, customer credentials, access tokens, `.env`, private references or rejected explorations. The included generic acting-demo timings and score are reference examples only.

Backgrounds and props are currently extension slots. Do not label them complete or production-tested until actual assets and review evidence are added.
