# Battle library progress

Through batch 097. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 9,600 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 9,650 |
| Missing | 50 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 9,600 |
| Approved in JSON | 0 |
| Pending in JSON | 9,650 |
| Audio generated | 0 |
| Terrestrial | 7750 / 7,800 |
| Aquatic | 1900 / 1,900 |
| Complete matchups | 965 |
| Partial matchups | 0 |
| Untouched matchups | 5 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 54.84 words. Delivery and timing still need listening tests.

## Completed expansion and future priorities

Batches 012–061 completed the previous 5,000 stories. Batches 062–066 added 500 stories and finished aquatic coverage. Batches 067–071 added 500 terrestrial stories. Batches 072–076 added 500 more. Batches 077–080 added 400 terrestrial stories. Batches 081–085 added 500 terrestrial stories. Batches 086–090 added 500 terrestrial stories. Batches 091–095 added 500 terrestrial stories. Current request covers batches 096–097. Completed 2 of 2 batches, with 0 stories remaining in this request. Next available batch is 098. No audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `098.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 98-107 · Giganotosaurus vs Utahraptor
- 98-99 · Giganotosaurus vs Carcharodontosaurus
- 99-100 · Carcharodontosaurus vs Acrocanthosaurus
- 99-107 · Carcharodontosaurus vs Utahraptor
- 99-165 · Carcharodontosaurus vs Troodon

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
