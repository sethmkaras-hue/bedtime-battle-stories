# Battle library progress

Through batch 059. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 5,800 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 5,850 |
| Missing | 3,850 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 5,800 |
| Approved in JSON | 0 |
| Pending in JSON | 5,850 |
| Audio generated | 0 |
| Terrestrial | 4090 / 7,800 |
| Aquatic | 1760 / 1,900 |
| Complete matchups | 585 |
| Partial matchups | 0 |
| Untouched matchups | 385 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 55.00 words. Delivery and timing still need listening tests.

## Next generation run

The current request spans batches 012–061 (5,000 new stories). Completed 48 of 50 batches and 4,800 new stories. Remaining in this run: 200 stories. Resume at batch 060, with no audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `060.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 4-102 · Allosaurus vs Tarbosaurus
- 5-97 · Diplodocus vs Suchomimus
- 6-72 · Brachiosaurus vs Argentinosaurus
- 8-74 · Parasaurolophus vs Dreadnoughtus
- 9-74 · Apatosaurus vs Dreadnoughtus
- 10-72 · Brontosaurus vs Argentinosaurus
- 12-97 · Deinonychus vs Suchomimus
- 143-155 · Thresher Shark vs Plesiosaurus
- 154-158 · Tylosaurus vs Kronosaurus
- 155-158 · Plesiosaurus vs Kronosaurus

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
