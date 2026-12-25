# Battle library progress

Through batch 096. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 9,500 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 9,550 |
| Missing | 150 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 9,500 |
| Approved in JSON | 0 |
| Pending in JSON | 9,550 |
| Audio generated | 0 |
| Terrestrial | 7650 / 7,800 |
| Aquatic | 1900 / 1,900 |
| Complete matchups | 955 |
| Partial matchups | 0 |
| Untouched matchups | 15 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 54.85 words. Delivery and timing still need listening tests.

## Completed expansion and future priorities

Batches 012–061 completed the previous 5,000 stories. Batches 062–066 added 500 stories and finished aquatic coverage. Batches 067–071 added 500 terrestrial stories. Batches 072–076 added 500 more. Batches 077–080 added 400 terrestrial stories. Batches 081–085 added 500 terrestrial stories. Batches 086–090 added 500 terrestrial stories. Batches 091–095 added 500 terrestrial stories. Current request covers batches 096–097. Completed 1 of 2 batches, with 100 stories remaining in this request. Next available batch is 097. No audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `097.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 14-58 · Iguanodon vs Kentrosaurus
- 18-103 · Dilophosaurus vs Albertosaurus
- 20-58 · Compsognathus vs Kentrosaurus
- 24-99 · Therizinosaurus vs Carcharodontosaurus
- 27-96 · Protoceratops vs Baryonyx
- 39-72 · Edmontosaurus vs Argentinosaurus
- 44-72 · Maiasaura vs Argentinosaurus
- 72-102 · Argentinosaurus vs Tarbosaurus
- 9-102 · Apatosaurus vs Tarbosaurus
- 98-103 · Giganotosaurus vs Albertosaurus

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
