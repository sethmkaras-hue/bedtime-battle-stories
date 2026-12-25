# Battle library progress

Through batch 085. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 8,400 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 8,450 |
| Missing | 1,250 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 8,400 |
| Approved in JSON | 0 |
| Pending in JSON | 8,450 |
| Audio generated | 0 |
| Terrestrial | 6550 / 7,800 |
| Aquatic | 1900 / 1,900 |
| Complete matchups | 845 |
| Partial matchups | 0 |
| Untouched matchups | 125 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 54.80 words. Delivery and timing still need listening tests.

## Completed expansion and future priorities

Batches 012–061 completed the previous 5,000 stories. Batches 062–066 added 500 stories and finished aquatic coverage. Batches 067–071 added 500 terrestrial stories. Batches 072–076 added 500 more. Batches 077–080 added 400 terrestrial stories. Current request covers batches 081–085. Completed 5 of 5 batches, with 0 stories remaining in this request. Next available batch is 086. No audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `086.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 100-103 · Acrocanthosaurus vs Albertosaurus
- 15-24 · Pachycephalosaurus vs Therizinosaurus
- 18-95 · Dilophosaurus vs Megalosaurus
- 21-40 · Gallimimus vs Corythosaurus
- 25-95 · Oviraptor vs Megalosaurus
- 29-44 · Styracosaurus vs Maiasaura
- 40-58 · Corythosaurus vs Kentrosaurus
- 58-103 · Kentrosaurus vs Albertosaurus
- 74-100 · Dreadnoughtus vs Acrocanthosaurus
- 95-165 · Megalosaurus vs Troodon

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
