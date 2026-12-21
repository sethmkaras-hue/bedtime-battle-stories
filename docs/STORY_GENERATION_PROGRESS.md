# Battle library progress

Through batch 027. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 2,600 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 2,650 |
| Missing | 7,050 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 2,600 |
| Approved in JSON | 0 |
| Pending in JSON | 2,650 |
| Audio generated | 0 |
| Terrestrial | 1850 / 7,800 |
| Aquatic | 800 / 1,900 |
| Complete matchups | 265 |
| Partial matchups | 0 |
| Untouched matchups | 705 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 55.43 words. Delivery and timing still need listening tests.

## Next generation run

The current request spans batches 012–061 (5,000 new stories). Completed 16 of 50 batches and 1,600 new stories. Remaining in this run: 3,400 stories. Resume at batch 028, with no audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `028.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 1-44 · Tyrannosaurus Rex vs Maiasaura
- 2-40 · Triceratops vs Corythosaurus
- 3-44 · Stegosaurus vs Maiasaura
- 7-39 · Ankylosaurus vs Edmontosaurus
- 11-74 · Velociraptor vs Dreadnoughtus
- 13-21 · Spinosaurus vs Gallimimus
- 16-97 · Carnotaurus vs Suchomimus
- 113-158 · Tiger Shark vs Kronosaurus
- 114-142 · Great Hammerhead Shark vs Goblin Shark
- 115-155 · Bull Shark vs Plesiosaurus

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
