# Reference style — baseline V4

## Construction lock

- Original geometric flat SVG characters: oversized distinct head geometry, small body, **no neck**.
- Rounded simple shapes, compact closed ears, oval palms/wrists, slightly longer slim arms; do not make legs excessively long.
- Face identity is not just a recolour. Retain each character's head, hair, eye/nose construction, accessories and outfit silhouette.
- Big round eyes with skin-coloured lids; **black pupils only**, no iris and no eye highlights.
- Feminine designs retain requested lashes, blush and pink lips. Older characters retain wrinkles where defined.
- Connected hair/cap/temples; no accidental scalp gaps. Do not reveal a bun through a fully covering veil.
- Flat Bangladesh-inspired colours, uniform outlines, no texture, pen-pressure, gradients, pixelation or boiling lines.
- Outline ink `#332f30`; model SVG parent stroke width 2.5 at a 440×640 coordinate system. Preserve rounded line joins and caps. Layered limb strokes are part of the spline rig.
- No Gumball direction. Do not import third-party cartoon characters. Emotional exaggeration can inform timing but must not turn the artwork into an anime look.

## Wardrobe / hair identity

| Asset ID | Wardrobe | Hair / head treatment |
|---|---|---|
| mitu | Salwar-kameez, one-shoulder dupatta, earrings and bangles | Side part, low bun |
| amena | Blouse, sari, head veil, earrings, nose stud and bangles | Covered hair; no bun through veil |
| anwar | Short-sleeve collar shirt and lungi | Swept short hair |
| karim | Panjabi, loose pajama, glasses | Grey comb-over |
| rakib | Tucked collar shirt, belt and trousers | Cropped short hair |
| mahbub | Rolled-sleeve untucked shirt and pants | Wavy hair |
| shiuli | Sari with uncovered head and folded shoulder drape | Braid |
| piu | Short-sleeve flared frock | Pigtails with clips |
| mitu_child | Top and separate skirt | Ponytail |
| rakib_child | T-shirt and shorts | Bowl cut |

The manifest's `cm` and family-role labels are inherited design metadata, not an authoritative age/height specification. Use drawn model landmarks for continuity. Do not infer story facts from those labels.

## Palette anchors

Mitu `#2e6f5e`; Amena `#657653`; Anwar `#52778b`; Karim `#e9dfc8`; Rakib `#62858a`; Mahbub `#b28450`; Shiuli `#b5654a`; Piu `#d6a63b`. Full skin/hair/trim colours are in the cast manifest. Some trouser colours are intentionally overridden in model geometry; do not assume `leg` alone is the final costume palette.

## Turnarounds and expressions

Native front, three-quarter, profile and back drawings; do not flatten a frontal face to fake a profile. Preserve near/far eye placement. Rear clothes have no front pockets/buttons/buckle; drape remains on the wearer's correct side. Expression changes must not change hair, costume or head identity. The 36 supported expression IDs live in `src/audited_face_v4.py`.

## Motion and future assets

Continuous rubber-style quadratic bends, not sharp angular elbows/knees. Facial expression, gaze, head tilt, body weight and hands should support one readable intention. Add anticipation, settle and hold time; avoid arbitrary continuous wobble. Check foot contact, hand/prop contact, silhouettes, occlusion and garment seams at speed and frame-by-frame.

New backgrounds and props should use the same flat palette discipline, rounded shapes and clean uniform outlines. Adjust outline scale deliberately for scene distance; do not paste portrait-scale strokes into far backgrounds. Add reusable depth layers and anchors, not story-specific text or narration.
