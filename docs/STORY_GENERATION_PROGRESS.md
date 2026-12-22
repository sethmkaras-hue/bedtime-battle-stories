# Battle library progress

Through batch 032. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 3,100 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 3,150 |
| Missing | 6,550 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 3,100 |
| Approved in JSON | 0 |
| Pending in JSON | 3,150 |
| Audio generated | 0 |
| Terrestrial | 2200 / 7,800 |
| Aquatic | 950 / 1,900 |
| Complete matchups | 315 |
| Partial matchups | 0 |
| Untouched matchups | 655 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 55.25 words. Delivery and timing still need listening tests.

## Next generation run

The current request spans batches 012–061 (5,000 new stories). Completed 21 of 50 batches and 2,100 new stories. Remaining in this run: 2,900 stories. Resume at batch 033, with no audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `033.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 1-9 · Tyrannosaurus Rex vs Apatosaurus
- 2-97 · Triceratops vs Suchomimus
- 3-99 · Stegosaurus vs Carcharodontosaurus
- 4-24 · Allosaurus vs Therizinosaurus
- 6-11 · Brachiosaurus vs Velociraptor
- 7-95 · Ankylosaurus vs Megalosaurus
- 8-16 · Parasaurolophus vs Carnotaurus
- 114-121 · Great Hammerhead Shark vs Greenland Shark
- 116-154 · Blue Shark vs Tylosaurus
- 118-167 · Nurse Shark vs Sawshark

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
