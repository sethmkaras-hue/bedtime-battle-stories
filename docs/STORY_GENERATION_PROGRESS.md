# Battle library progress

Through batch 088. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 8,700 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 8,750 |
| Missing | 950 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 8,700 |
| Approved in JSON | 0 |
| Pending in JSON | 8,750 |
| Audio generated | 0 |
| Terrestrial | 6850 / 7,800 |
| Aquatic | 1900 / 1,900 |
| Complete matchups | 875 |
| Partial matchups | 0 |
| Untouched matchups | 95 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 54.81 words. Delivery and timing still need listening tests.

## Completed expansion and future priorities

Batches 012–061 completed the previous 5,000 stories. Batches 062–066 added 500 stories and finished aquatic coverage. Batches 067–071 added 500 terrestrial stories. Batches 072–076 added 500 more. Batches 077–080 added 400 terrestrial stories. Batches 081–085 added 500 terrestrial stories. Current request covers batches 086–090. Completed 3 of 5 batches, with 200 stories remaining in this request. Next available batch is 089. No audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `089.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 12-100 · Deinonychus vs Acrocanthosaurus
- 15-44 · Pachycephalosaurus vs Maiasaura
- 20-102 · Compsognathus vs Tarbosaurus
- 24-100 · Therizinosaurus vs Acrocanthosaurus
- 27-102 · Protoceratops vs Tarbosaurus
- 29-97 · Styracosaurus vs Suchomimus
- 40-96 · Corythosaurus vs Baryonyx
- 58-97 · Kentrosaurus vs Suchomimus
- 74-96 · Dreadnoughtus vs Baryonyx
- 96-102 · Baryonyx vs Tarbosaurus

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
