# Battle library progress

Through batch 087. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 8,600 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 8,650 |
| Missing | 1,050 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 8,600 |
| Approved in JSON | 0 |
| Pending in JSON | 8,650 |
| Audio generated | 0 |
| Terrestrial | 6750 / 7,800 |
| Aquatic | 1900 / 1,900 |
| Complete matchups | 865 |
| Partial matchups | 0 |
| Untouched matchups | 105 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 54.81 words. Delivery and timing still need listening tests.

## Completed expansion and future priorities

Batches 012–061 completed the previous 5,000 stories. Batches 062–066 added 500 stories and finished aquatic coverage. Batches 067–071 added 500 terrestrial stories. Batches 072–076 added 500 more. Batches 077–080 added 400 terrestrial stories. Batches 081–085 added 500 terrestrial stories. Current request covers batches 086–090. Completed 2 of 5 batches, with 300 stories remaining in this request. Next available batch is 088. No audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `088.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 107-165 · Utahraptor vs Troodon
- 15-40 · Pachycephalosaurus vs Corythosaurus
- 18-99 · Dilophosaurus vs Carcharodontosaurus
- 21-74 · Gallimimus vs Dreadnoughtus
- 27-100 · Protoceratops vs Acrocanthosaurus
- 29-96 · Styracosaurus vs Baryonyx
- 40-95 · Corythosaurus vs Megalosaurus
- 58-95 · Kentrosaurus vs Megalosaurus
- 74-95 · Dreadnoughtus vs Megalosaurus
- 96-100 · Baryonyx vs Acrocanthosaurus

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
