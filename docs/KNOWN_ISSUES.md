# Known issues — learn from the film, do not canonize its errors

## Owner's assessment

The owner explicitly said the full film has **many mistakes**, but intends to upload this version to YouTube and improve the next video. No detailed new defect list was supplied in that message. Do not invent a list of owner-reported defects or mark this film perfect/user-approved.

## Proven technical evidence, not an artistic verdict

The full 947.833333s review export has 22,748 frames, 1920×1080 at 24fps, passed full audio/video decode, zero all-black frames, measured changing-frame fraction 0.9492703 and original-narration correlation 0.9999383. Its byte size is 63,185,493. These measurements do not establish compelling acting, exact phonemes, accurate contact or good pacing.

The original sequence 04 failed its unchanged >80% motion test (2409/3303 changing frames). A corrected full rerender passed after independent breathing, nod and insert-camera corrections. This proves the measured failure was addressed, not that subtle breathing alone is sufficient animation.

## Uncertified / implementation limits to inspect and improve

| Area | Evidence/limitation | Next production must do |
|---|---|---|
| Dialogue timing | Archived ASR/DP word alignment was not listening-certified; 42 flags remained. Known earlier disagreements include D001 start near 41.04 vs proposal 42.32 and D030 around 515.84–517.58 vs older 517.42 proposal. These are review leads, not substitute certified timestamps. | Align/check against the NEW audio; never reuse film timestamps or label letter-based mouths exact phonemes. |
| Mouth shapes | Original film approximates shape from Bengali letters and RMS energy, not acoustic phonemes. | Generic runtime defaults heuristic OFF. Supply checked visemes or explicitly label an opt-in rough preview. |
| Acting/camera | Much of the rig/staging is frontal and wide; dynamic head angle is not fully rotated body animation. Tiny continuous motion can pass a metric while a scene remains boring. | Direct actions and shot variety; use genuinely different body intentions and reactions. |
| Contacts | Several poses use hardcoded world-space wrists, stretched spline arms, seated overrides and cut-based prop placement. No general IK/collision/cloth solver is claimed. | Inspect reach/grip/release, foot support, furniture and child scale at actual speed and contact frames. |
| Sari | Final pallu interaction is a bespoke panel/hand-target approximation. | Refine topology, two-hand grip and folds; don't paste it over a different body/wardrobe blindly. |
| Seated/floor poses | Amena has a special floor-sitting patch; other seated characters do not share a universal floor-sitting rig. | Use correct support/hip/knee/foot geometry rather than moving a chair pose down. |
| Environment research | 27 variants / 15 families were produced, but the requested per-location reference quota and cultural/geographic audit remain incomplete. | Research and inspect relevant references for important new sets. |
| House geography/old cup | Old cracked cup is initially at Mitu's kitchen; later shelf placement at Amena's is an unresolved story continuity/location issue. No transfer should be invented. | Establish and document prop ownership/location in a new-story ledger. |
| Bubble QA | Camera-aware bubble/tail avoids tested faces, including portraits. This does not automatically guarantee that every hand/hero prop remains unobscured. | Review every page/speaker/pose/crop and extend exclusion regions when necessary. |
| Source architecture | Archived production uses Python SVG/CairoSVG + FFmpeg; TypeScript/Remotion is assembly scaffolding, not a fully ported animated rig. | State engine truthfully. A future React port needs actual implementation/testing. |
| Full review | No genuine complete listening/artistic certification was recorded for the uploaded review. | Complete those reviews and document actual results; never flip flags just to unblock a final file. |

## Status vocabulary

- **Locked baseline:** preserved character/source reference, not automatic approval of every scene.
- **Film-used reference:** appeared in the archived project; can still be wrong.
- **Technical pass:** file/frame/decode/audio/motion gates passed.
- **Owner-selected upload:** owner accepts using THIS version despite defects.
- **Artistically approved/final:** requires genuine review/approval; not granted by the above.

The library extracts and documents useful assets, not a promise that every extracted asset or motion is production-ready in an arbitrary new scene.
