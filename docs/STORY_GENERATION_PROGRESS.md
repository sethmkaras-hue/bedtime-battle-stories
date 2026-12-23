# Battle library progress

Through batch 066. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 6,500 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 6,550 |
| Missing | 3,150 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 6,500 |
| Approved in JSON | 0 |
| Pending in JSON | 6,550 |
| Audio generated | 0 |
| Terrestrial | 4650 / 7,800 |
| Aquatic | 1900 / 1,900 |
| Complete matchups | 655 |
| Partial matchups | 0 |
| Untouched matchups | 315 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 54.96 words. Delivery and timing still need listening tests.

## Completed expansion and future priorities

Batches 012–061 completed the previous 5,000 stories. Batches 062–066 add 500 stories. Completed 5 of 5 batches with 0 stories remaining in this expansion. Next available batch is 067. No audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `067.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 17-103 · Ceratosaurus vs Albertosaurus
- 14-25 · Iguanodon vs Oviraptor
- 15-100 · Pachycephalosaurus vs Acrocanthosaurus
- 18-39 · Dilophosaurus vs Edmontosaurus
- 17-40 · Ceratosaurus vs Corythosaurus
- 18-20 · Dilophosaurus vs Compsognathus
- 20-95 · Compsognathus vs Megalosaurus
- 21-96 · Gallimimus vs Baryonyx
- 24-27 · Therizinosaurus vs Protoceratops
- 25-39 · Oviraptor vs Edmontosaurus

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
