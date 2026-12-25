# Battle library progress

Through batch 080. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 7,900 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 7,950 |
| Missing | 1,750 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 7,900 |
| Approved in JSON | 0 |
| Pending in JSON | 7,950 |
| Audio generated | 0 |
| Terrestrial | 6050 / 7,800 |
| Aquatic | 1900 / 1,900 |
| Complete matchups | 795 |
| Partial matchups | 0 |
| Untouched matchups | 175 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 54.85 words. Delivery and timing still need listening tests.

## Completed expansion and future priorities

Batches 012–061 completed the previous 5,000 stories. Batches 062–066 added 500 stories and finished aquatic coverage. Batches 067–071 added 500 terrestrial stories. Batches 072–076 added 500 more. Batches 077–080 added 400 terrestrial stories. Next available batch is 081. No audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `081.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 10-98 · Brontosaurus vs Giganotosaurus
- 15-102 · Pachycephalosaurus vs Tarbosaurus
- 18-29 · Dilophosaurus vs Styracosaurus
- 21-24 · Gallimimus vs Therizinosaurus
- 25-40 · Oviraptor vs Corythosaurus
- 29-107 · Styracosaurus vs Utahraptor
- 39-99 · Edmontosaurus vs Carcharodontosaurus
- 5-165 · Diplodocus vs Troodon
- 72-96 · Argentinosaurus vs Baryonyx
- 9-99 · Apatosaurus vs Carcharodontosaurus

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
