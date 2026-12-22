# Battle library progress

Through batch 055. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 5,400 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 5,450 |
| Missing | 4,250 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 5,400 |
| Approved in JSON | 0 |
| Pending in JSON | 5,450 |
| Audio generated | 0 |
| Terrestrial | 3810 / 7,800 |
| Aquatic | 1640 / 1,900 |
| Complete matchups | 545 |
| Partial matchups | 0 |
| Untouched matchups | 425 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 55.03 words. Delivery and timing still need listening tests.

## Next generation run

The current request spans batches 012–061 (5,000 new stories). Completed 44 of 50 batches and 4,400 new stories. Remaining in this run: 600 stories. Resume at batch 056, with no audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `056.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 4-97 · Allosaurus vs Suchomimus
- 5-58 · Diplodocus vs Kentrosaurus
- 6-44 · Brachiosaurus vs Maiasaura
- 8-72 · Parasaurolophus vs Argentinosaurus
- 9-40 · Apatosaurus vs Corythosaurus
- 10-39 · Brontosaurus vs Edmontosaurus
- 12-74 · Deinonychus vs Dreadnoughtus
- 131-159 · Blacktip Reef Shark vs Liopleurodon
- 135-155 · Lemon Shark vs Plesiosaurus
- 142-158 · Goblin Shark vs Kronosaurus

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
