# Battle library progress

Through batch 068. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 6,700 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 6,750 |
| Missing | 2,950 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 6,700 |
| Approved in JSON | 0 |
| Pending in JSON | 6,750 |
| Audio generated | 0 |
| Terrestrial | 4850 / 7,800 |
| Aquatic | 1900 / 1,900 |
| Complete matchups | 675 |
| Partial matchups | 0 |
| Untouched matchups | 295 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 54.95 words. Delivery and timing still need listening tests.

## Completed expansion and future priorities

Batches 012–061 completed the previous 5,000 stories. Batches 062–066 added 500 stories and finished aquatic coverage. Batches 067–071 cover 500 terrestrial stories. Completed 2 of 5 batches with 300 stories remaining in this expansion. Next available batch is 069. No audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `069.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 17-24 · Ceratosaurus vs Therizinosaurus
- 27-74 · Protoceratops vs Dreadnoughtus
- 39-95 · Edmontosaurus vs Megalosaurus
- 96-99 · Baryonyx vs Carcharodontosaurus
- 15-99 · Pachycephalosaurus vs Carcharodontosaurus
- 25-74 · Oviraptor vs Dreadnoughtus
- 103-165 · Albertosaurus vs Troodon
- 29-58 · Styracosaurus vs Kentrosaurus
- 102-103 · Tarbosaurus vs Albertosaurus
- 15-21 · Pachycephalosaurus vs Gallimimus

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
