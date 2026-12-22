# Battle library progress

Through batch 035. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 3,400 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 3,450 |
| Missing | 6,250 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 3,400 |
| Approved in JSON | 0 |
| Pending in JSON | 3,450 |
| Audio generated | 0 |
| Terrestrial | 2410 / 7,800 |
| Aquatic | 1040 / 1,900 |
| Complete matchups | 345 |
| Partial matchups | 0 |
| Untouched matchups | 625 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 55.18 words. Delivery and timing still need listening tests.

## Next generation run

The current request spans batches 012–061 (5,000 new stories). Completed 24 of 50 batches and 2,400 new stories. Remaining in this run: 2,600 stories. Resume at batch 036, with no audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `036.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 2-20 · Triceratops vs Compsognathus
- 3-74 · Stegosaurus vs Dreadnoughtus
- 4-14 · Allosaurus vs Iguanodon
- 5-18 · Diplodocus vs Dilophosaurus
- 6-12 · Brachiosaurus vs Deinonychus
- 8-13 · Parasaurolophus vs Spinosaurus
- 9-11 · Apatosaurus vs Velociraptor
- 116-118 · Blue Shark vs Nurse Shark
- 117-167 · Shortfin Mako Shark vs Sawshark
- 121-154 · Greenland Shark vs Tylosaurus

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
