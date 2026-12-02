# Maa-er Pashe Arekta Chair — full film + editable raw/source case study

**Owner-selected for YouTube despite many mistakes. NOT a golden quality master.** Use it to understand the implementation and intended style; read [known issues](../../docs/KNOWN_ISSUES.md) before reusing its actions.

## Watch / download

- [Full 1080p MP4 in this repository](../../reference/films/maa-chair/Maa_er_Pashe_Arekta_Chair_Full_Review_1080p.mp4)
- [Direct MP4 download](https://raw.githubusercontent.com/gdboy8777-source/assets-library-and-reference-style/main/reference/films/maa-chair/Maa_er_Pashe_Arekta_Chair_Full_Review_1080p.mp4)
- [Drive watch](https://drive.google.com/file/d/1nIB4k3QK2mdqezdR4PDnXarbKGGIpjlX/view)
- [Drive download](https://drive.google.com/uc?id=1nIB4k3QK2mdqezdR4PDnXarbKGGIpjlX&export=download)

Duration 947.833333 seconds (original audio 947.83s), 1920×1080, 24fps, 22,748 frames, 63,185,493 bytes. MP4 SHA256: `cf23b6366ab5d59228f3a91539766347551a753736b95c82a3804830d07914c6`.

## What 'raw files' means here

This is code-authored animation: editable raw is **Python/SVG, assets, original WAV, script/storyboard, dialogue timing/direction JSON and TypeScript assembly scaffold**. There is no Blender/After Effects/Premiere project to invent. Individual exported frame sequences are regenerable, not all stored as huge duplicate images.

`source/` contains:
- `inputs/narration.wav`: exact original PCM narration; no generated replacement.
- `inputs/script.txt`, supplied storyboard/style/skill documents: historical production inputs, subject to current owner instructions; not a reason to resurrect superseded texture/design rules.
- `scripts/build_film_sequence_01.py` … `07.py`: all seven directed animation passes.
- `scripts/film_dialogue_runtime.py`, `film_late_stage.py`, `film_sequence_io.py`: original film mouth/bubble/acting/I/O implementation.
- `scripts/build_environment_redesign_v3.py` and required geometry/support: rebuildable stages/props.
- `approvals/environment_redesign_v3/backgrounds/`: original 27 film-used SVG sets.
- `production/full_film_v1/`: dialogue directions, unverified word evidence, measured render receipts and full-export QC.
- `vendor/reference-assets/`: minimal embedded original pinned V4 runtime/fonts/dependency lock, so this snapshot does NOT require a nested submodule checkout.
- `src/`, `package*.json`, `tsconfig.json`: Remotion assembly scaffold, not a React port of the Python character rig.

[Source snapshot manifest](source_snapshot.json) records the original production repository/commit, pinned character baseline and every bundled source-file hash. One obsolete absolute workspace dependency fallback was removed for portability; original and packaged hashes are recorded separately.

The film's `IO.provenance()` originally discovers Git commits via parent directories. Inside this archived nested source it can discover the enclosing library commit instead. **Use `source_snapshot.json` for historical production provenance**; do not misreport a newly generated nested-source receipt as the original runner receipt. Keep original measured receipts separate from regenerated ones.

## Reproduce a still or all seven parts

Run from the raw snapshot root, NOT the library root:

```bash
cd examples/film-maa-chair/source
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-film.txt
# Cairo system library must also be installed.
python scripts/build_film_sequence_07.py
# Outputs storyboard stills/contact sheet, not a movie.
python scripts/build_film_sequence_07.py --render
python scripts/verify_film_sequence.py 07
```

All parts (sequential on a small local machine; prefer remote runners for production):

```bash
for part in 01 02 03 04 05 06 07; do
  python scripts/build_film_sequence_${part}.py --render
  python scripts/verify_film_sequence.py "$part" || exit 1
done
python scripts/assemble_film_review.py
```

This creates a full-length **review** MP4 using locally generated sequences. Do not add `--download-run` to reproduce indefinitely: old GitHub Actions artifacts expire; the checked-in source, original audio and full MP4 are durable.

Exact byte-identical H.264 output across operating systems/encoder versions is not promised. Compare source/timing, frame coverage, image/audio behavior and newly measured verification receipts; do not overwrite historical provenance to claim a hash match.

The final Remotion preparer intentionally still refuses to mark this film final while timing/artistic review is unverified. Do not flip flags to get a green deliverable. The owner chose this known-flawed MP4 for upload; preserve that history honestly.

## For a different story

**Do not use this film's narration, story or timestamps.** Use [`examples/new-story-template`](../new-story-template/) and the generic `src/` modules. Keep your new production files in a separate pinned film repository. Add reviewed reusable assets back to the library, not your whole new story by default.
