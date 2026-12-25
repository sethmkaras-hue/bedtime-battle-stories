# Battle library progress

Through batch 084. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 8,300 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 8,350 |
| Missing | 1,350 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 8,300 |
| Approved in JSON | 0 |
| Pending in JSON | 8,350 |
| Audio generated | 0 |
| Terrestrial | 6450 / 7,800 |
| Aquatic | 1900 / 1,900 |
| Complete matchups | 835 |
| Partial matchups | 0 |
| Untouched matchups | 135 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 54.80 words. Delivery and timing still need listening tests.

## Completed expansion and future priorities

Batches 012–061 completed the previous 5,000 stories. Batches 062–066 added 500 stories and finished aquatic coverage. Batches 067–071 added 500 terrestrial stories. Batches 072–076 added 500 more. Batches 077–080 added 400 terrestrial stories. Current request covers batches 081–085. Completed 4 of 5 batches, with 100 stories remaining in this request. Next available batch is 085. No audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `085.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 10-99 · Brontosaurus vs Carcharodontosaurus
- 15-107 · Pachycephalosaurus vs Utahraptor
- 18-44 · Dilophosaurus vs Maiasaura
- 21-25 · Gallimimus vs Oviraptor
- 25-44 · Oviraptor vs Maiasaura
- 29-165 · Styracosaurus vs Troodon
- 40-107 · Corythosaurus vs Utahraptor
- 58-100 · Kentrosaurus vs Acrocanthosaurus
- 72-97 · Argentinosaurus vs Suchomimus
- 95-100 · Megalosaurus vs Acrocanthosaurus

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
