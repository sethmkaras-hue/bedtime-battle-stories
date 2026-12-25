# Battle library progress

Through batch 083. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 8,200 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 8,250 |
| Missing | 1,450 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 8,200 |
| Approved in JSON | 0 |
| Pending in JSON | 8,250 |
| Audio generated | 0 |
| Terrestrial | 6350 / 7,800 |
| Aquatic | 1900 / 1,900 |
| Complete matchups | 825 |
| Partial matchups | 0 |
| Untouched matchups | 145 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 54.81 words. Delivery and timing still need listening tests.

## Completed expansion and future priorities

Batches 012–061 completed the previous 5,000 stories. Batches 062–066 added 500 stories and finished aquatic coverage. Batches 067–071 added 500 terrestrial stories. Batches 072–076 added 500 more. Batches 077–080 added 400 terrestrial stories. Current request covers batches 081–085. Completed 3 of 5 batches, with 200 stories remaining in this request. Next available batch is 084. No audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `084.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 10-96 · Brontosaurus vs Baryonyx
- 14-98 · Iguanodon vs Giganotosaurus
- 18-27 · Dilophosaurus vs Protoceratops
- 21-165 · Gallimimus vs Troodon
- 25-29 · Oviraptor vs Styracosaurus
- 29-102 · Styracosaurus vs Tarbosaurus
- 39-98 · Edmontosaurus vs Giganotosaurus
- 5-100 · Diplodocus vs Acrocanthosaurus
- 72-95 · Argentinosaurus vs Megalosaurus
- 9-98 · Apatosaurus vs Giganotosaurus

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
