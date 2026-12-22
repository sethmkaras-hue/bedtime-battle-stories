# Battle library progress

Through batch 053. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 5,200 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 5,250 |
| Missing | 4,450 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 5,200 |
| Approved in JSON | 0 |
| Pending in JSON | 5,250 |
| Audio generated | 0 |
| Terrestrial | 3670 / 7,800 |
| Aquatic | 1580 / 1,900 |
| Complete matchups | 525 |
| Partial matchups | 0 |
| Untouched matchups | 445 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 55.04 words. Delivery and timing still need listening tests.

## Next generation run

The current request spans batches 012–061 (5,000 new stories). Completed 42 of 50 batches and 4,200 new stories. Remaining in this run: 800 stories. Resume at batch 054, with no audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `054.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 4-95 · Allosaurus vs Megalosaurus
- 5-40 · Diplodocus vs Corythosaurus
- 6-39 · Brachiosaurus vs Edmontosaurus
- 8-44 · Parasaurolophus vs Maiasaura
- 9-29 · Apatosaurus vs Styracosaurus
- 10-27 · Brontosaurus vs Protoceratops
- 12-58 · Deinonychus vs Kentrosaurus
- 131-155 · Blacktip Reef Shark vs Plesiosaurus
- 135-143 · Lemon Shark vs Thresher Shark
- 142-154 · Goblin Shark vs Tylosaurus

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
