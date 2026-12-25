# Battle library progress

Through batch 092. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 9,100 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 9,150 |
| Missing | 550 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 9,100 |
| Approved in JSON | 0 |
| Pending in JSON | 9,150 |
| Audio generated | 0 |
| Terrestrial | 7250 / 7,800 |
| Aquatic | 1900 / 1,900 |
| Complete matchups | 915 |
| Partial matchups | 0 |
| Untouched matchups | 55 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 54.86 words. Delivery and timing still need listening tests.

## Completed expansion and future priorities

Batches 012–061 completed the previous 5,000 stories. Batches 062–066 added 500 stories and finished aquatic coverage. Batches 067–071 added 500 terrestrial stories. Batches 072–076 added 500 more. Batches 077–080 added 400 terrestrial stories. Batches 081–085 added 500 terrestrial stories. Batches 086–090 added 500 terrestrial stories. Current request covers batches 091–095. Completed 2 of 5 batches, with 300 stories remaining in this request. Next available batch is 093. No audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `093.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 14-165 · Iguanodon vs Troodon
- 17-27 · Ceratosaurus vs Protoceratops
- 20-21 · Compsognathus vs Gallimimus
- 24-39 · Therizinosaurus vs Edmontosaurus
- 27-40 · Protoceratops vs Corythosaurus
- 39-103 · Edmontosaurus vs Albertosaurus
- 44-100 · Maiasaura vs Acrocanthosaurus
- 6-103 · Brachiosaurus vs Albertosaurus
- 8-103 · Parasaurolophus vs Albertosaurus
- 97-103 · Suchomimus vs Albertosaurus

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
