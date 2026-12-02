# Character model pack audit — revision 04

## Scope
The latest 73-page V3 static character pack: all 10 designs, front / three-quarter / profile / back, all 36 emotions in paired front/profile views, and Amena's two sari palettes. This does not certify the film, old rigs, physical-acting packs or unbuilt angles.

## Confirmed findings and corrections
1. **Different emotion labels pointed to identical artwork.** V3 front: sad/worried/pleading, affection/proud, tired/bored. V3 profile: sad/worried/pleading/guilty, hurt/tired/bored, affection/proud. Raster comparison found 60 repeated-expression groups across the ten character/view combinations. Changed emotionally relevant mouth, eyebrow, eyelid and gaze geometry rather than adding arbitrary distinguishing marks. V4 raster scan: zero exact duplicate bust renders within each character/view's 36 emotions. This is not a guarantee that every emotion will be equally legible to every viewer.
2. **Three-quarter face was a compressed front face.** The previous horizontal scale also squeezed stroke widths and left weak depth cues. Replaced with native coordinate placement for two eyes, a narrower far-eye aperture/pupil, nose, mouth, wrinkles and glasses. No face-wide horizontal scale remains. Hair identity stays V4.
3. **Profile nose was an outlined oval placed on the old front-like skull.** Rebuilt forehead/bridge/nose/lip-side/jaw as a single smooth skin contour. Retained geometric head-family differences and original flat palette.
4. **Profile mouth location was a global compromise.** Added head-family-specific mouth anchors, then tested lower-face features against head silhouette for all 720 character/expression/view combinations. No outside-head pixels in the tested y225:270 region at 440x640 and alpha threshold128. This test excludes accessories and is not an all-feature anatomy certification.
5. **Chest pockets vanished in the turned views.** Restored three-quarter pocket contours and a narrow visible profile pocket lip for Anwar, Rakib and Mahbub. Rear views still omit front pockets.
6. **Rear earrings were missing.** Added visible rear earrings at the ear bases on uncovered feminine designs; covered Amena's rear remains occluded by veil.
7. **Turnaround alignment guides were arbitrary decoration.** Repositioned guides using the actual viewport transform and crown/shoulder/foot landmarks; stopped describing all head extents as mathematically identical across angles.
8. **Some fraction glyphs were unsupported by the sheet font.** Replaced the three-quarter symbol in revised captions/proof with ASCII 3/4; Bengali view labels remain spelled out.
9. **Prior checks covered bounds only on neutral models.** Expanded bounds/render/XML/reference checks to every one of 768 SVGs, with completeness and exact body-fragment reuse checks for 720 expression files. Added a machine-readable emotion-to-file manifest.

## Preserved
Original V4 front identity and hairstyles; flat SVG geometry, no necks, black pupils without iris/highlight, current differentiated wardrobes, shorter child bodies, connected sleeves/forearms, cuffs, bangles, sari palettes and overall presentation.

## Verification completed
- 768 expected SVGs present; no missing or unexpected SVGs.
- All 768 parse and render, have unique IDs within each file, resolved local clip references, no embedded raster/gradients/external hrefs, and non-empty alpha bounds strictly inside 440x640.
- All 720 expression files contain the exact shared body fragment for their character/view.
- All 720 lower-face containment checks pass under the stated mask/threshold.
- Raster uniqueness checked for all 36 emotions per character/view: V3 60 duplicate groups, V4 zero.
- Manual visual review: all ten four-angle turnaround pages on a contact sheet; all 60 expression pages in ten character-specific six-page review sheets; enlarged Mitu/Amena turnarounds, Mitu expression batch2, Karim expression batch4, and before/after proof. This is not a full-resolution pixel-by-pixel manual inspection of every page.

## Delivered files
`approvals/character_designs/audited_model_pack_v4/`
- Complete_Character_Model_Pack_V4.pdf — 73 pages.
- Turnarounds_And_Continuity_V4.pdf — 13 pages.
- All_Cast_36_Expressions_Front_Side_V4.pdf — 60 pages.
- Audit_Before_After_V4.pdf — one-page visual comparison.
- Editable_Character_Model_SVGs_V4.zip — 768 editable SVGs plus cast/emotion manifests and test reports.
- exhaustive_audit.json — per-asset results and duplicate/containment checks.

## Still open — not falsely marked fixed
- Left-facing and rear-three-quarter models are not in this four-angle pack.
- Static profiles and native three-quarter placements are stylized drawings, not validated rotating 3D forms or turn-interpolation frames.
- Rubber-bend clothed poses, sitting sari drape, walk cycles, prop grips and phoneme lip-sync are not motion-tested.
- Full artistic review of turn-to-turn volume, asymmetrical cloth continuity during motion, and emotion readability remains necessary.
- Older physical-acting/turnaround packs and the film remain unchanged. No production approval or defect-free status asserted.

## Rebuild
1. `python scripts/build_audited_model_pack_v4.py`
2. `python scripts/verify_audited_model_pack_v4.py`
The builder uses the concrete `scripts/audited_face_v4.py` library. The V3 deliverable is preserved separately and must not be confused with this audit revision.
