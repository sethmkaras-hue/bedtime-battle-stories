# Battle library progress

Through batch 058. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 5,700 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 5,750 |
| Missing | 3,950 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 5,700 |
| Approved in JSON | 0 |
| Pending in JSON | 5,750 |
| Audio generated | 0 |
| Terrestrial | 4020 / 7,800 |
| Aquatic | 1730 / 1,900 |
| Complete matchups | 575 |
| Partial matchups | 0 |
| Untouched matchups | 395 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 55.00 words. Delivery and timing still need listening tests.

## Next generation run

The current request spans batches 012–061 (5,000 new stories). Completed 47 of 50 batches and 4,700 new stories. Remaining in this run: 300 stories. Resume at batch 059, with no audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `059.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 4-100 · Allosaurus vs Acrocanthosaurus
- 5-96 · Diplodocus vs Baryonyx
- 6-97 · Brachiosaurus vs Suchomimus
- 8-58 · Parasaurolophus vs Kentrosaurus
- 9-72 · Apatosaurus vs Argentinosaurus
- 10-58 · Brontosaurus vs Kentrosaurus
- 12-96 · Deinonychus vs Baryonyx
- 142-167 · Goblin Shark vs Sawshark
- 143-154 · Thresher Shark vs Tylosaurus
- 154-155 · Tylosaurus vs Plesiosaurus

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
