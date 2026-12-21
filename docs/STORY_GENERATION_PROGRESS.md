# Battle library progress

Through batch 023. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 2,200 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 2,250 |
| Missing | 7,450 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 2,200 |
| Approved in JSON | 0 |
| Pending in JSON | 2,250 |
| Audio generated | 0 |
| Terrestrial | 1570 / 7,800 |
| Aquatic | 680 / 1,900 |
| Complete matchups | 225 |
| Partial matchups | 0 |
| Untouched matchups | 745 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 55.52 words. Delivery and timing still need listening tests.

## Next generation run

The current request spans batches 012–061 (5,000 new stories). Completed 12 of 50 batches and 1,200 new stories. Remaining in this run: 3,800 stories. Resume at batch 024, with no audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `024.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 1-25 · Tyrannosaurus Rex vs Oviraptor
- 2-18 · Triceratops vs Dilophosaurus
- 3-100 · Stegosaurus vs Acrocanthosaurus
- 7-100 · Ankylosaurus vs Acrocanthosaurus
- 11-39 · Velociraptor vs Edmontosaurus
- 13-40 · Spinosaurus vs Corythosaurus
- 16-44 · Carnotaurus vs Maiasaura
- 113-131 · Tiger Shark vs Blacktip Reef Shark
- 114-135 · Great Hammerhead Shark vs Lemon Shark
- 115-143 · Bull Shark vs Thresher Shark

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
