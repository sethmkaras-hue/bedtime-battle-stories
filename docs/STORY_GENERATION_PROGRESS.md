# Battle library progress

Through batch 077. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 7,600 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 7,650 |
| Missing | 2,050 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 7,600 |
| Approved in JSON | 0 |
| Pending in JSON | 7,650 |
| Audio generated | 0 |
| Terrestrial | 5750 / 7,800 |
| Aquatic | 1900 / 1,900 |
| Complete matchups | 765 |
| Partial matchups | 0 |
| Untouched matchups | 205 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 54.94 words. Delivery and timing still need listening tests.

## Completed expansion and future priorities

Batches 012–061 completed the previous 5,000 stories. Batches 062–066 added 500 stories and finished aquatic coverage. Batches 067–071 added 500 terrestrial stories. Batches 072–076 added 500 more. Batch 077 added 100 terrestrial stories. Next available batch is 078. No audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `078.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 10-100 · Brontosaurus vs Acrocanthosaurus
- 14-74 · Iguanodon vs Dreadnoughtus
- 18-165 · Dilophosaurus vs Troodon
- 20-96 · Compsognathus vs Baryonyx
- 25-102 · Oviraptor vs Tarbosaurus
- 27-97 · Protoceratops vs Suchomimus
- 39-74 · Edmontosaurus vs Dreadnoughtus
- 44-74 · Maiasaura vs Dreadnoughtus
- 72-103 · Argentinosaurus vs Albertosaurus
- 9-103 · Apatosaurus vs Albertosaurus

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
