# Battle library progress

Through batch 067. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 6,600 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 6,650 |
| Missing | 3,050 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 6,600 |
| Approved in JSON | 0 |
| Pending in JSON | 6,650 |
| Audio generated | 0 |
| Terrestrial | 4750 / 7,800 |
| Aquatic | 1900 / 1,900 |
| Complete matchups | 665 |
| Partial matchups | 0 |
| Untouched matchups | 305 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 54.96 words. Delivery and timing still need listening tests.

## Completed expansion and future priorities

Batches 012–061 completed the previous 5,000 stories. Batches 062–066 added 500 stories and finished aquatic coverage. Batches 067–071 cover 500 terrestrial stories. Completed 1 of 5 batches with 400 stories remaining in this expansion. Next available batch is 068. No audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `068.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 8-99 · Parasaurolophus vs Carcharodontosaurus
- 95-103 · Megalosaurus vs Albertosaurus
- 20-97 · Compsognathus vs Suchomimus
- 15-25 · Pachycephalosaurus vs Oviraptor
- 100-107 · Acrocanthosaurus vs Utahraptor
- 40-103 · Corythosaurus vs Albertosaurus
- 17-20 · Ceratosaurus vs Compsognathus
- 17-72 · Ceratosaurus vs Argentinosaurus
- 29-39 · Styracosaurus vs Edmontosaurus
- 18-102 · Dilophosaurus vs Tarbosaurus

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
