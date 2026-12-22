# Battle library progress

Through batch 054. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 5,300 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 5,350 |
| Missing | 4,350 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 5,300 |
| Approved in JSON | 0 |
| Pending in JSON | 5,350 |
| Audio generated | 0 |
| Terrestrial | 3740 / 7,800 |
| Aquatic | 1610 / 1,900 |
| Complete matchups | 535 |
| Partial matchups | 0 |
| Untouched matchups | 435 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 55.06 words. Delivery and timing still need listening tests.

## Next generation run

The current request spans batches 012–061 (5,000 new stories). Completed 43 of 50 batches and 4,300 new stories. Remaining in this run: 700 stories. Resume at batch 055, with no audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `055.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 4-96 · Allosaurus vs Baryonyx
- 5-44 · Diplodocus vs Maiasaura
- 6-58 · Brachiosaurus vs Kentrosaurus
- 8-40 · Parasaurolophus vs Corythosaurus
- 9-39 · Apatosaurus vs Edmontosaurus
- 10-29 · Brontosaurus vs Styracosaurus
- 12-27 · Deinonychus vs Protoceratops
- 131-158 · Blacktip Reef Shark vs Kronosaurus
- 135-154 · Lemon Shark vs Tylosaurus
- 142-143 · Goblin Shark vs Thresher Shark

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
