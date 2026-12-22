# Battle library progress

Through batch 047. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 4,600 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 4,650 |
| Missing | 5,050 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 4,600 |
| Approved in JSON | 0 |
| Pending in JSON | 4,650 |
| Audio generated | 0 |
| Terrestrial | 3250 / 7,800 |
| Aquatic | 1400 / 1,900 |
| Complete matchups | 465 |
| Partial matchups | 0 |
| Untouched matchups | 505 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 55.01 words. Delivery and timing still need listening tests.

## Next generation run

The current request spans batches 012–061 (5,000 new stories). Completed 36 of 50 batches and 3,600 new stories. Remaining in this run: 1,400 stories. Resume at batch 048, with no audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `048.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 4-39 · Allosaurus vs Edmontosaurus
- 5-21 · Diplodocus vs Gallimimus
- 6-20 · Brachiosaurus vs Compsognathus
- 8-24 · Parasaurolophus vs Therizinosaurus
- 9-17 · Apatosaurus vs Ceratosaurus
- 10-18 · Brontosaurus vs Dilophosaurus
- 12-25 · Deinonychus vs Oviraptor
- 112-153 · Whale Shark vs Mosasaurus
- 118-158 · Nurse Shark vs Kronosaurus
- 121-143 · Greenland Shark vs Thresher Shark

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
