# Battle library progress

Through batch 093. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 9,200 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 9,250 |
| Missing | 450 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 9,200 |
| Approved in JSON | 0 |
| Pending in JSON | 9,250 |
| Audio generated | 0 |
| Terrestrial | 7350 / 7,800 |
| Aquatic | 1900 / 1,900 |
| Complete matchups | 925 |
| Partial matchups | 0 |
| Untouched matchups | 45 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 54.87 words. Delivery and timing still need listening tests.

## Completed expansion and future priorities

Batches 012–061 completed the previous 5,000 stories. Batches 062–066 added 500 stories and finished aquatic coverage. Batches 067–071 added 500 terrestrial stories. Batches 072–076 added 500 more. Batches 077–080 added 400 terrestrial stories. Batches 081–085 added 500 terrestrial stories. Batches 086–090 added 500 terrestrial stories. Current request covers batches 091–095. Completed 3 of 5 batches, with 200 stories remaining in this request. Next available batch is 094. No audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `094.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 14-29 · Iguanodon vs Styracosaurus
- 17-29 · Ceratosaurus vs Styracosaurus
- 20-27 · Compsognathus vs Protoceratops
- 24-44 · Therizinosaurus vs Maiasaura
- 27-44 · Protoceratops vs Maiasaura
- 39-40 · Edmontosaurus vs Corythosaurus
- 44-103 · Maiasaura vs Albertosaurus
- 6-165 · Brachiosaurus vs Troodon
- 8-165 · Parasaurolophus vs Troodon
- 97-165 · Suchomimus vs Troodon

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
