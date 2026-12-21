# Battle library progress

Through batch 025. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 2,400 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 2,450 |
| Missing | 7,250 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 2,400 |
| Approved in JSON | 0 |
| Pending in JSON | 2,450 |
| Audio generated | 0 |
| Terrestrial | 1710 / 7,800 |
| Aquatic | 740 / 1,900 |
| Complete matchups | 245 |
| Partial matchups | 0 |
| Untouched matchups | 725 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 55.50 words. Delivery and timing still need listening tests.

## Next generation run

The current request spans batches 012–061 (5,000 new stories). Completed 14 of 50 batches and 1,400 new stories. Remaining in this run: 3,600 stories. Resume at batch 026, with no audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `026.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 1-39 · Tyrannosaurus Rex vs Edmontosaurus
- 2-27 · Triceratops vs Protoceratops
- 3-27 · Stegosaurus vs Protoceratops
- 7-21 · Ankylosaurus vs Gallimimus
- 11-40 · Velociraptor vs Corythosaurus
- 13-72 · Spinosaurus vs Argentinosaurus
- 16-72 · Carnotaurus vs Argentinosaurus
- 113-143 · Tiger Shark vs Thresher Shark
- 114-155 · Great Hammerhead Shark vs Plesiosaurus
- 115-131 · Bull Shark vs Blacktip Reef Shark

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
