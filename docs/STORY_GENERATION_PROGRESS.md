# Battle library progress

Through batch 021. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 2,000 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 2,050 |
| Missing | 7,650 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 2,000 |
| Approved in JSON | 0 |
| Pending in JSON | 2,050 |
| Audio generated | 0 |
| Terrestrial | 1430 / 7,800 |
| Aquatic | 620 / 1,900 |
| Complete matchups | 205 |
| Partial matchups | 0 |
| Untouched matchups | 765 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 55.58 words. Delivery and timing still need listening tests.

## Next generation run

The current request spans batches 012–061 (5,000 new stories). Completed 10 of 50 batches and 1,000 new stories. Remaining in this run: 4,000 stories. Resume at batch 022, with no audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `022.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 1-100 · Tyrannosaurus Rex vs Acrocanthosaurus
- 2-103 · Triceratops vs Albertosaurus
- 3-102 · Stegosaurus vs Tarbosaurus
- 7-10 · Ankylosaurus vs Brontosaurus
- 11-102 · Velociraptor vs Tarbosaurus
- 13-39 · Spinosaurus vs Edmontosaurus
- 16-100 · Carnotaurus vs Acrocanthosaurus
- 113-118 · Tiger Shark vs Nurse Shark
- 114-116 · Great Hammerhead Shark vs Blue Shark
- 115-121 · Bull Shark vs Greenland Shark

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
