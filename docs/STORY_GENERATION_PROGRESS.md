# Battle library progress

Through batch 094. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 9,300 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 9,350 |
| Missing | 350 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 9,300 |
| Approved in JSON | 0 |
| Pending in JSON | 9,350 |
| Audio generated | 0 |
| Terrestrial | 7450 / 7,800 |
| Aquatic | 1900 / 1,900 |
| Complete matchups | 935 |
| Partial matchups | 0 |
| Untouched matchups | 35 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 54.88 words. Delivery and timing still need listening tests.

## Completed expansion and future priorities

Batches 012–061 completed the previous 5,000 stories. Batches 062–066 added 500 stories and finished aquatic coverage. Batches 067–071 added 500 terrestrial stories. Batches 072–076 added 500 more. Batches 077–080 added 400 terrestrial stories. Batches 081–085 added 500 terrestrial stories. Batches 086–090 added 500 terrestrial stories. Current request covers batches 091–095. Completed 4 of 5 batches, with 100 stories remaining in this request. Next available batch is 095. No audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `095.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 14-40 · Iguanodon vs Corythosaurus
- 17-58 · Ceratosaurus vs Kentrosaurus
- 20-39 · Compsognathus vs Edmontosaurus
- 24-74 · Therizinosaurus vs Dreadnoughtus
- 27-58 · Protoceratops vs Kentrosaurus
- 39-44 · Edmontosaurus vs Maiasaura
- 44-107 · Maiasaura vs Utahraptor
- 6-98 · Brachiosaurus vs Giganotosaurus
- 8-98 · Parasaurolophus vs Giganotosaurus
- 97-99 · Suchomimus vs Carcharodontosaurus

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
