# Battle library progress

Through batch 076. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 7,500 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 7,550 |
| Missing | 2,150 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 7,500 |
| Approved in JSON | 0 |
| Pending in JSON | 7,550 |
| Audio generated | 0 |
| Terrestrial | 5650 / 7,800 |
| Aquatic | 1900 / 1,900 |
| Complete matchups | 755 |
| Partial matchups | 0 |
| Untouched matchups | 215 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 54.97 words. Delivery and timing still need listening tests.

## Completed expansion and future priorities

Batches 012–061 completed the previous 5,000 stories. Batches 062–066 added 500 stories and finished aquatic coverage. Batches 067–071 added 500 terrestrial stories. Batches 072–076 cover the next 500. Completed 5 of 5 batches with 0 stories remaining in this expansion. Next available batch is 077. No audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `077.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 98-165 · Giganotosaurus vs Troodon
- 27-39 · Protoceratops vs Edmontosaurus
- 95-107 · Megalosaurus vs Utahraptor
- 58-96 · Kentrosaurus vs Baryonyx
- 99-103 · Carcharodontosaurus vs Albertosaurus
- 18-40 · Dilophosaurus vs Corythosaurus
- 74-97 · Dreadnoughtus vs Suchomimus
- 10-97 · Brontosaurus vs Suchomimus
- 18-72 · Dilophosaurus vs Argentinosaurus
- 44-58 · Maiasaura vs Kentrosaurus

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
