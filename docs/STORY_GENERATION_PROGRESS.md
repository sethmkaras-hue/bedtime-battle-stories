# Battle library progress

Through batch 052. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 5,100 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 5,150 |
| Missing | 4,550 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 5,100 |
| Approved in JSON | 0 |
| Pending in JSON | 5,150 |
| Audio generated | 0 |
| Terrestrial | 3600 / 7,800 |
| Aquatic | 1550 / 1,900 |
| Complete matchups | 515 |
| Partial matchups | 0 |
| Untouched matchups | 455 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 55.03 words. Delivery and timing still need listening tests.

## Next generation run

The current request spans batches 012–061 (5,000 new stories). Completed 41 of 50 batches and 4,100 new stories. Remaining in this run: 900 stories. Resume at batch 053, with no audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `053.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 4-74 · Allosaurus vs Dreadnoughtus
- 5-39 · Diplodocus vs Edmontosaurus
- 6-40 · Brachiosaurus vs Corythosaurus
- 8-29 · Parasaurolophus vs Styracosaurus
- 9-44 · Apatosaurus vs Maiasaura
- 10-25 · Brontosaurus vs Oviraptor
- 12-24 · Deinonychus vs Therizinosaurus
- 112-167 · Whale Shark vs Sawshark
- 131-154 · Blacktip Reef Shark vs Tylosaurus
- 135-142 · Lemon Shark vs Goblin Shark

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
