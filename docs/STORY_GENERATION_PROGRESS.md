# Battle library progress

Through batch 020. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 1,900 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 1,950 |
| Missing | 7,750 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 1,900 |
| Approved in JSON | 0 |
| Pending in JSON | 1,950 |
| Audio generated | 0 |
| Terrestrial | 1360 / 7,800 |
| Aquatic | 590 / 1,900 |
| Complete matchups | 195 |
| Partial matchups | 0 |
| Untouched matchups | 775 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 55.63 words. Delivery and timing still need listening tests.

## Next generation run

The current request spans batches 012–061 (5,000 new stories). Completed 9 of 50 batches and 900 new stories. Remaining in this run: 4,100 stories. Resume at batch 021, with no audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `021.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 1-10 · Tyrannosaurus Rex vs Brontosaurus
- 2-102 · Triceratops vs Tarbosaurus
- 3-103 · Stegosaurus vs Albertosaurus
- 7-18 · Ankylosaurus vs Dilophosaurus
- 11-100 · Velociraptor vs Acrocanthosaurus
- 13-17 · Spinosaurus vs Ceratosaurus
- 16-18 · Carnotaurus vs Dilophosaurus
- 113-117 · Tiger Shark vs Shortfin Mako Shark
- 114-118 · Great Hammerhead Shark vs Nurse Shark
- 115-116 · Bull Shark vs Blue Shark

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
