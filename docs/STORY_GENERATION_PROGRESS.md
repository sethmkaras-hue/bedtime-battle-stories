# Battle library progress

Through batch 070. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 6,900 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 6,950 |
| Missing | 2,750 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 6,900 |
| Approved in JSON | 0 |
| Pending in JSON | 6,950 |
| Audio generated | 0 |
| Terrestrial | 5050 / 7,800 |
| Aquatic | 1900 / 1,900 |
| Complete matchups | 695 |
| Partial matchups | 0 |
| Untouched matchups | 275 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 54.96 words. Delivery and timing still need listening tests.

## Completed expansion and future priorities

Batches 012–061 completed the previous 5,000 stories. Batches 062–066 added 500 stories and finished aquatic coverage. Batches 067–071 cover 500 terrestrial stories. Completed 4 of 5 batches with 100 stories remaining in this expansion. Next available batch is 071. No audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `071.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 25-97 · Oviraptor vs Suchomimus
- 25-98 · Oviraptor vs Giganotosaurus
- 29-103 · Styracosaurus vs Albertosaurus
- 21-107 · Gallimimus vs Utahraptor
- 58-74 · Kentrosaurus vs Dreadnoughtus
- 98-100 · Giganotosaurus vs Acrocanthosaurus
- 15-96 · Pachycephalosaurus vs Baryonyx
- 102-165 · Tarbosaurus vs Troodon
- 25-27 · Oviraptor vs Protoceratops
- 20-72 · Compsognathus vs Argentinosaurus

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
