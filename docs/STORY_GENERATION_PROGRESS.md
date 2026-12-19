# Battle library progress

Through batch 013. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 1,200 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 1,250 |
| Missing | 8,450 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 1,200 |
| Approved in JSON | 0 |
| Pending in JSON | 1,250 |
| Audio generated | 0 |
| Terrestrial | 870 / 7,800 |
| Aquatic | 380 / 1,900 |
| Complete matchups | 125 |
| Partial matchups | 0 |
| Untouched matchups | 845 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 55.01 words. Delivery and timing still need listening tests.

## Next generation run

The current request spans batches 012–061 (5,000 new stories). Completed 2 of 50 batches and 200 new stories. Remaining in this run: 4,800 stories. Resume at batch 014, with no audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `014.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 1-14 · Tyrannosaurus Rex vs Iguanodon
- 2-15 · Triceratops vs Pachycephalosaurus
- 3-107 · Stegosaurus vs Utahraptor
- 7-17 · Ankylosaurus vs Ceratosaurus
- 11-29 · Velociraptor vs Styracosaurus
- 13-14 · Spinosaurus vs Iguanodon
- 16-58 · Carnotaurus vs Kentrosaurus
- 111-116 · Great White Shark vs Blue Shark
- 113-154 · Tiger Shark vs Tylosaurus
- 135-166 · Lemon Shark vs Megalodon

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
