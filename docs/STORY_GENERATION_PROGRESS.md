# Battle library progress

Through batch 075. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 7,400 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 7,450 |
| Missing | 2,250 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 7,400 |
| Approved in JSON | 0 |
| Pending in JSON | 7,450 |
| Audio generated | 0 |
| Terrestrial | 5550 / 7,800 |
| Aquatic | 1900 / 1,900 |
| Complete matchups | 745 |
| Partial matchups | 0 |
| Untouched matchups | 225 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 54.99 words. Delivery and timing still need listening tests.

## Completed expansion and future priorities

Batches 012–061 completed the previous 5,000 stories. Batches 062–066 added 500 stories and finished aquatic coverage. Batches 067–071 added 500 terrestrial stories. Batches 072–076 cover the next 500. Completed 4 of 5 batches with 100 stories remaining in this expansion. Next available batch is 076. No audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `076.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 12-103 · Deinonychus vs Albertosaurus
- 39-107 · Edmontosaurus vs Utahraptor
- 21-72 · Gallimimus vs Argentinosaurus
- 17-98 · Ceratosaurus vs Giganotosaurus
- 40-100 · Corythosaurus vs Acrocanthosaurus
- 20-98 · Compsognathus vs Giganotosaurus
- 21-98 · Gallimimus vs Giganotosaurus
- 25-100 · Oviraptor vs Acrocanthosaurus
- 97-102 · Suchomimus vs Tarbosaurus
- 102-107 · Tarbosaurus vs Utahraptor

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
