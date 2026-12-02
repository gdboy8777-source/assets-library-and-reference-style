# QA and status

## Baseline evidence

The supplied static audit covered 768 model SVGs, 73 PDF pages, XML, unique IDs and resolved internal references, no embedded raster/gradients/external images, rendered containment and expression-body reuse. Exact raster duplicate groups decreased from 60 in the superseded comparison pack to 0. Hash uniqueness does not prove emotional readability. Audit evidence is retained in `reference/audit/`; historical paths in those reports describe evidence provenance, not runtime dependencies.

The first 60-second acting reel received positive user feedback. The independent library renderer retains the same rig/acting and replaces its film-title banner with a neutral library heading. A new current-wardrobe 10-page acting PDF and 80 pose SVGs are generated from this rig, rather than preserving superseded outfit sheets.

## Current local checks

`python scripts/validate_library.py` checks the locked file hashes; all static SVG XML, clipping references and no-external-media constraints; model-source regeneration against 760 exported baseline drawings; and sample renderability for every character, head view and extreme pose. The eight sari variants remain checked as exported assets. Validation emits `docs/validation_results.json`.

The standalone full reel is rendered from the new library; it has no dependency on another repository or hardcoded workspace paths. Full video decode/duration checks are separate from artistic approval. Passing tests does not certify convincing motion.

## Open limits

- Most acting staging is frontal; head views can switch but bodies are not smoothly turning 3D rigs.
- Baseline keyed faces change discretely. The added dialogue runtime supports explicit visemes; its opt-in letter/energy heuristic is not exact phoneme lip-sync.
- No general cloth simulation or production-ready seated sari rig.
- Natural support/foot planting and hand-prop contact require shot-specific visual review.
- Legacy height/role manifest values are design notes, not authoritative story specifications.
- The added environment/prop pack is film-used reference with incomplete research/continuity certification.

Review all new actions at speed and frame-by-frame before film production. New productions belong in their own repositories by default. The owner explicitly authorized the historical film/raw case study added in v1.1. Read docs/KNOWN_ISSUES.md; its upload selection is not artistic approval.
