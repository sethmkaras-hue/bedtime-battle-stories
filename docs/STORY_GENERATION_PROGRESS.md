# Battle library progress

Through batch 071. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 7,000 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 7,050 |
| Missing | 2,650 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 7,000 |
| Approved in JSON | 0 |
| Pending in JSON | 7,050 |
| Audio generated | 0 |
| Terrestrial | 5150 / 7,800 |
| Aquatic | 1900 / 1,900 |
| Complete matchups | 705 |
| Partial matchups | 0 |
| Untouched matchups | 265 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 54.96 words. Delivery and timing still need listening tests.

## Completed expansion and future priorities

Batches 012–061 completed the previous 5,000 stories. Batches 062–066 added 500 stories and finished aquatic coverage. Batches 067–071 cover 500 terrestrial stories. Completed 5 of 5 batches with 0 stories remaining in this expansion. Next available batch is 072. No audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `072.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 18-100 · Dilophosaurus vs Acrocanthosaurus
- 72-98 · Argentinosaurus vs Giganotosaurus
- 25-58 · Oviraptor vs Kentrosaurus
- 58-165 · Kentrosaurus vs Troodon
- 14-24 · Iguanodon vs Therizinosaurus
- 95-98 · Megalosaurus vs Giganotosaurus
- 12-102 · Deinonychus vs Tarbosaurus
- 97-107 · Suchomimus vs Utahraptor
- 44-96 · Maiasaura vs Baryonyx
- 40-102 · Corythosaurus vs Tarbosaurus

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
