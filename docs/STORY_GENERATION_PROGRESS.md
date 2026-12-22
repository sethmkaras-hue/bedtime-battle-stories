# Battle library progress

Through batch 051. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 5,000 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 5,050 |
| Missing | 4,650 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 5,000 |
| Approved in JSON | 0 |
| Pending in JSON | 5,050 |
| Audio generated | 0 |
| Terrestrial | 3530 / 7,800 |
| Aquatic | 1520 / 1,900 |
| Complete matchups | 505 |
| Partial matchups | 0 |
| Untouched matchups | 465 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 55.02 words. Delivery and timing still need listening tests.

## Next generation run

The current request spans batches 012–061 (5,000 new stories). Completed 40 of 50 batches and 4,000 new stories. Remaining in this run: 1,000 stories. Resume at batch 052, with no audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `052.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 4-72 · Allosaurus vs Argentinosaurus
- 5-29 · Diplodocus vs Styracosaurus
- 6-27 · Brachiosaurus vs Protoceratops
- 8-39 · Parasaurolophus vs Edmontosaurus
- 9-25 · Apatosaurus vs Oviraptor
- 10-24 · Brontosaurus vs Therizinosaurus
- 12-40 · Deinonychus vs Corythosaurus
- 112-159 · Whale Shark vs Liopleurodon
- 121-167 · Greenland Shark vs Sawshark
- 131-143 · Blacktip Reef Shark vs Thresher Shark

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
