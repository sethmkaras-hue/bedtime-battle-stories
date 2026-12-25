# Battle library progress

Through batch 079. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 7,800 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 7,850 |
| Missing | 1,850 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 7,800 |
| Approved in JSON | 0 |
| Pending in JSON | 7,850 |
| Audio generated | 0 |
| Terrestrial | 5950 / 7,800 |
| Aquatic | 1900 / 1,900 |
| Complete matchups | 785 |
| Partial matchups | 0 |
| Untouched matchups | 185 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 54.88 words. Delivery and timing still need listening tests.

## Completed expansion and future priorities

Batches 012–061 completed the previous 5,000 stories. Batches 062–066 added 500 stories and finished aquatic coverage. Batches 067–071 added 500 terrestrial stories. Batches 072–076 added 500 more. Batches 077–079 added 300 terrestrial stories. Next available batch is 080. No audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `080.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 100-102 · Acrocanthosaurus vs Tarbosaurus
- 15-18 · Pachycephalosaurus vs Dilophosaurus
- 18-74 · Dilophosaurus vs Dreadnoughtus
- 21-29 · Gallimimus vs Styracosaurus
- 25-72 · Oviraptor vs Argentinosaurus
- 29-40 · Styracosaurus vs Corythosaurus
- 40-44 · Corythosaurus vs Maiasaura
- 58-102 · Kentrosaurus vs Tarbosaurus
- 72-99 · Argentinosaurus vs Carcharodontosaurus
- 95-102 · Megalosaurus vs Tarbosaurus

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
