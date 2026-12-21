# Battle library progress

Through batch 026. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 2,500 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 2,550 |
| Missing | 7,150 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 2,500 |
| Approved in JSON | 0 |
| Pending in JSON | 2,550 |
| Audio generated | 0 |
| Terrestrial | 1780 / 7,800 |
| Aquatic | 770 / 1,900 |
| Complete matchups | 255 |
| Partial matchups | 0 |
| Untouched matchups | 715 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 55.48 words. Delivery and timing still need listening tests.

## Next generation run

The current request spans batches 012–061 (5,000 new stories). Completed 15 of 50 batches and 1,500 new stories. Remaining in this run: 3,500 stories. Resume at batch 027, with no audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `027.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 1-40 · Tyrannosaurus Rex vs Corythosaurus
- 2-44 · Triceratops vs Maiasaura
- 3-39 · Stegosaurus vs Edmontosaurus
- 7-40 · Ankylosaurus vs Corythosaurus
- 11-72 · Velociraptor vs Argentinosaurus
- 13-74 · Spinosaurus vs Dreadnoughtus
- 16-95 · Carnotaurus vs Megalosaurus
- 113-142 · Tiger Shark vs Goblin Shark
- 114-158 · Great Hammerhead Shark vs Kronosaurus
- 115-135 · Bull Shark vs Lemon Shark

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
