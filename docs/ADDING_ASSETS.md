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

## Keep out / authorized case-study exception

Never include credentials, access tokens, .env, private references or unrelated personal data. New production stories/audio remain in their own production repo by default. The owner has explicitly authorized THIS historical film + narration/source as `examples/film-maa-chair/` and `reference/films/maa-chair/`; that is the limited exception to the old library-only policy.

Backgrounds/props now include the documented 27-stage and 33-prop production pack. They are film-used references, not a guarantee of completed research or universally correct physical interaction. See AGENTS.md and KNOWN_ISSUES.md.
