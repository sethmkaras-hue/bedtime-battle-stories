# Battle library progress

Through batch 081. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 8,000 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 8,050 |
| Missing | 1,650 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 8,000 |
| Approved in JSON | 0 |
| Pending in JSON | 8,050 |
| Audio generated | 0 |
| Terrestrial | 6150 / 7,800 |
| Aquatic | 1900 / 1,900 |
| Complete matchups | 805 |
| Partial matchups | 0 |
| Untouched matchups | 165 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 54.83 words. Delivery and timing still need listening tests.

## Completed expansion and future priorities

Batches 012–061 completed the previous 5,000 stories. Batches 062–066 added 500 stories and finished aquatic coverage. Batches 067–071 added 500 terrestrial stories. Batches 072–076 added 500 more. Batches 077–080 added 400 terrestrial stories. Current request covers batches 081–085. Completed 1 of 5 batches, with 400 stories remaining in this request. Next available batch is 082. No audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `082.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 10-102 · Brontosaurus vs Tarbosaurus
- 14-95 · Iguanodon vs Megalosaurus
- 18-21 · Dilophosaurus vs Gallimimus
- 20-99 · Compsognathus vs Carcharodontosaurus
- 25-103 · Oviraptor vs Albertosaurus
- 27-98 · Protoceratops vs Giganotosaurus
- 39-96 · Edmontosaurus vs Baryonyx
- 44-97 · Maiasaura vs Suchomimus
- 72-165 · Argentinosaurus vs Troodon
- 9-107 · Apatosaurus vs Utahraptor

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
