# Battle library progress

Through batch 060. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 5,900 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 5,950 |
| Missing | 3,750 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 5,900 |
| Approved in JSON | 0 |
| Pending in JSON | 5,950 |
| Audio generated | 0 |
| Terrestrial | 4160 / 7,800 |
| Aquatic | 1790 / 1,900 |
| Complete matchups | 595 |
| Partial matchups | 0 |
| Untouched matchups | 375 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 55.01 words. Delivery and timing still need listening tests.

## Next generation run

The current request spans batches 012–061 (5,000 new stories). Completed 49 of 50 batches and 4,900 new stories. Remaining in this run: 100 stories. Resume at batch 061, with no audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `061.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 4-103 · Allosaurus vs Albertosaurus
- 5-72 · Diplodocus vs Argentinosaurus
- 6-74 · Brachiosaurus vs Dreadnoughtus
- 8-95 · Parasaurolophus vs Megalosaurus
- 9-95 · Apatosaurus vs Megalosaurus
- 10-74 · Brontosaurus vs Dreadnoughtus
- 12-44 · Deinonychus vs Maiasaura
- 143-158 · Thresher Shark vs Kronosaurus
- 154-167 · Tylosaurus vs Sawshark
- 155-159 · Plesiosaurus vs Liopleurodon

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
