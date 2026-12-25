# Battle library progress

Through batch 091. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 9,000 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 9,050 |
| Missing | 650 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 9,000 |
| Approved in JSON | 0 |
| Pending in JSON | 9,050 |
| Audio generated | 0 |
| Terrestrial | 7150 / 7,800 |
| Aquatic | 1900 / 1,900 |
| Complete matchups | 905 |
| Partial matchups | 0 |
| Untouched matchups | 65 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 54.84 words. Delivery and timing still need listening tests.

## Completed expansion and future priorities

Batches 012–061 completed the previous 5,000 stories. Batches 062–066 added 500 stories and finished aquatic coverage. Batches 067–071 added 500 terrestrial stories. Batches 072–076 added 500 more. Batches 077–080 added 400 terrestrial stories. Batches 081–085 added 500 terrestrial stories. Batches 086–090 added 500 terrestrial stories. Current request covers batches 091–095. Completed 1 of 5 batches, with 400 stories remaining in this request. Next available batch is 092. No audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `092.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 14-102 · Iguanodon vs Tarbosaurus
- 15-95 · Pachycephalosaurus vs Megalosaurus
- 20-165 · Compsognathus vs Troodon
- 24-29 · Therizinosaurus vs Styracosaurus
- 27-29 · Protoceratops vs Styracosaurus
- 39-102 · Edmontosaurus vs Tarbosaurus
- 40-99 · Corythosaurus vs Carcharodontosaurus
- 6-102 · Brachiosaurus vs Tarbosaurus
- 8-102 · Parasaurolophus vs Tarbosaurus
- 97-100 · Suchomimus vs Acrocanthosaurus

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
