# Battle library progress

Through batch 024. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 2,300 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 2,350 |
| Missing | 7,350 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 2,300 |
| Approved in JSON | 0 |
| Pending in JSON | 2,350 |
| Audio generated | 0 |
| Terrestrial | 1640 / 7,800 |
| Aquatic | 710 / 1,900 |
| Complete matchups | 235 |
| Partial matchups | 0 |
| Untouched matchups | 735 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 55.52 words. Delivery and timing still need listening tests.

## Next generation run

The current request spans batches 012–061 (5,000 new stories). Completed 13 of 50 batches and 1,300 new stories. Remaining in this run: 3,700 stories. Resume at batch 025, with no audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `025.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 1-27 · Tyrannosaurus Rex vs Protoceratops
- 2-39 · Triceratops vs Edmontosaurus
- 3-21 · Stegosaurus vs Gallimimus
- 7-27 · Ankylosaurus vs Protoceratops
- 11-44 · Velociraptor vs Maiasaura
- 13-58 · Spinosaurus vs Kentrosaurus
- 16-40 · Carnotaurus vs Corythosaurus
- 113-155 · Tiger Shark vs Plesiosaurus
- 114-154 · Great Hammerhead Shark vs Tylosaurus
- 115-158 · Bull Shark vs Kronosaurus

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
