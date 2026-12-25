# Battle library progress

Through batch 072. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 7,100 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 7,150 |
| Missing | 2,550 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 7,100 |
| Approved in JSON | 0 |
| Pending in JSON | 7,150 |
| Audio generated | 0 |
| Terrestrial | 5250 / 7,800 |
| Aquatic | 1900 / 1,900 |
| Complete matchups | 715 |
| Partial matchups | 0 |
| Untouched matchups | 255 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 54.97 words. Delivery and timing still need listening tests.

## Completed expansion and future priorities

Batches 012–061 completed the previous 5,000 stories. Batches 062–066 added 500 stories and finished aquatic coverage. Batches 067–071 added 500 terrestrial stories. Batches 072–076 cover the next 500. Completed 1 of 5 batches with 400 stories remaining in this expansion. Next available batch is 073. No audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `073.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 24-58 · Therizinosaurus vs Kentrosaurus
- 44-102 · Maiasaura vs Tarbosaurus
- 14-107 · Iguanodon vs Utahraptor
- 12-98 · Deinonychus vs Giganotosaurus
- 27-72 · Protoceratops vs Argentinosaurus
- 74-103 · Dreadnoughtus vs Albertosaurus
- 58-98 · Kentrosaurus vs Giganotosaurus
- 99-102 · Carcharodontosaurus vs Tarbosaurus
- 24-40 · Therizinosaurus vs Corythosaurus
- 21-97 · Gallimimus vs Suchomimus

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
