# Battle library progress

Through batch 086. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 8,500 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 8,550 |
| Missing | 1,150 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 8,500 |
| Approved in JSON | 0 |
| Pending in JSON | 8,550 |
| Audio generated | 0 |
| Terrestrial | 6650 / 7,800 |
| Aquatic | 1900 / 1,900 |
| Complete matchups | 855 |
| Partial matchups | 0 |
| Untouched matchups | 115 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 54.80 words. Delivery and timing still need listening tests.

## Completed expansion and future priorities

Batches 012–061 completed the previous 5,000 stories. Batches 062–066 added 500 stories and finished aquatic coverage. Batches 067–071 added 500 terrestrial stories. Batches 072–076 added 500 more. Batches 077–080 added 400 terrestrial stories. Batches 081–085 added 500 terrestrial stories. Current request covers batches 086–090. Completed 1 of 5 batches, with 400 stories remaining in this request. Next available batch is 087. No audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `087.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 100-165 · Acrocanthosaurus vs Troodon
- 15-29 · Pachycephalosaurus vs Styracosaurus
- 18-96 · Dilophosaurus vs Baryonyx
- 21-44 · Gallimimus vs Maiasaura
- 25-96 · Oviraptor vs Baryonyx
- 29-72 · Styracosaurus vs Argentinosaurus
- 40-72 · Corythosaurus vs Argentinosaurus
- 58-107 · Kentrosaurus vs Utahraptor
- 74-107 · Dreadnoughtus vs Utahraptor
- 95-96 · Megalosaurus vs Baryonyx

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
