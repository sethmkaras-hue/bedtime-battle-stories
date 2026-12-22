# Battle library progress

Through batch 050. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 4,900 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 4,950 |
| Missing | 4,750 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 4,900 |
| Approved in JSON | 0 |
| Pending in JSON | 4,950 |
| Audio generated | 0 |
| Terrestrial | 3460 / 7,800 |
| Aquatic | 1490 / 1,900 |
| Complete matchups | 495 |
| Partial matchups | 0 |
| Untouched matchups | 475 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 55.01 words. Delivery and timing still need listening tests.

## Next generation run

The current request spans batches 012–061 (5,000 new stories). Completed 39 of 50 batches and 3,900 new stories. Remaining in this run: 1,100 stories. Resume at batch 051, with no audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `051.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 4-58 · Allosaurus vs Kentrosaurus
- 5-27 · Diplodocus vs Protoceratops
- 6-29 · Brachiosaurus vs Styracosaurus
- 8-25 · Parasaurolophus vs Oviraptor
- 9-24 · Apatosaurus vs Therizinosaurus
- 10-21 · Brontosaurus vs Gallimimus
- 12-39 · Deinonychus vs Edmontosaurus
- 112-158 · Whale Shark vs Kronosaurus
- 121-159 · Greenland Shark vs Liopleurodon
- 131-142 · Blacktip Reef Shark vs Goblin Shark

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
