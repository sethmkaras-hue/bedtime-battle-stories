# Battle library progress

Through batch 019. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 1,800 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 1,850 |
| Missing | 7,850 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 1,800 |
| Approved in JSON | 0 |
| Pending in JSON | 1,850 |
| Audio generated | 0 |
| Terrestrial | 1290 / 7,800 |
| Aquatic | 560 / 1,900 |
| Complete matchups | 185 |
| Partial matchups | 0 |
| Untouched matchups | 785 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 55.62 words. Delivery and timing still need listening tests.

## Next generation run

The current request spans batches 012–061 (5,000 new stories). Completed 8 of 50 batches and 800 new stories. Remaining in this run: 4,200 stories. Resume at batch 020, with no audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `020.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 1-103 · Tyrannosaurus Rex vs Albertosaurus
- 2-10 · Triceratops vs Brontosaurus
- 3-18 · Stegosaurus vs Dilophosaurus
- 7-12 · Ankylosaurus vs Deinonychus
- 11-17 · Velociraptor vs Ceratosaurus
- 13-100 · Spinosaurus vs Acrocanthosaurus
- 16-102 · Carnotaurus vs Tarbosaurus
- 113-114 · Tiger Shark vs Great Hammerhead Shark
- 114-117 · Great Hammerhead Shark vs Shortfin Mako Shark
- 115-118 · Bull Shark vs Nurse Shark

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
