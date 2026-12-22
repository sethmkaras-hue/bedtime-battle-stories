# Battle library progress

Through batch 030. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 2,900 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 2,950 |
| Missing | 6,750 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 2,900 |
| Approved in JSON | 0 |
| Pending in JSON | 2,950 |
| Audio generated | 0 |
| Terrestrial | 2060 / 7,800 |
| Aquatic | 890 / 1,900 |
| Complete matchups | 295 |
| Partial matchups | 0 |
| Untouched matchups | 675 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 55.33 words. Delivery and timing still need listening tests.

## Next generation run

The current request spans batches 012–061 (5,000 new stories). Completed 19 of 50 batches and 1,900 new stories. Remaining in this run: 3,100 stories. Resume at batch 031, with no audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `031.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 1-74 · Tyrannosaurus Rex vs Dreadnoughtus
- 2-95 · Triceratops vs Megalosaurus
- 3-40 · Stegosaurus vs Corythosaurus
- 4-12 · Allosaurus vs Deinonychus
- 5-103 · Diplodocus vs Albertosaurus
- 7-72 · Ankylosaurus vs Argentinosaurus
- 11-20 · Velociraptor vs Compsognathus
- 113-135 · Tiger Shark vs Lemon Shark
- 114-167 · Great Hammerhead Shark vs Sawshark
- 115-142 · Bull Shark vs Goblin Shark

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
