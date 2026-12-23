# Battle library progress

Through batch 057. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 5,600 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 5,650 |
| Missing | 4,050 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 5,600 |
| Approved in JSON | 0 |
| Pending in JSON | 5,650 |
| Audio generated | 0 |
| Terrestrial | 3950 / 7,800 |
| Aquatic | 1700 / 1,900 |
| Complete matchups | 565 |
| Partial matchups | 0 |
| Untouched matchups | 405 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 54.99 words. Delivery and timing still need listening tests.

## Next generation run

The current request spans batches 012–061 (5,000 new stories). Completed 46 of 50 batches and 4,600 new stories. Remaining in this run: 400 stories. Resume at batch 058, with no audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `058.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 4-99 · Allosaurus vs Carcharodontosaurus
- 5-95 · Diplodocus vs Megalosaurus
- 6-96 · Brachiosaurus vs Baryonyx
- 8-97 · Parasaurolophus vs Suchomimus
- 9-58 · Apatosaurus vs Kentrosaurus
- 10-44 · Brontosaurus vs Maiasaura
- 12-95 · Deinonychus vs Megalosaurus
- 135-159 · Lemon Shark vs Liopleurodon
- 135-167 · Lemon Shark vs Sawshark
- 142-159 · Goblin Shark vs Liopleurodon

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
