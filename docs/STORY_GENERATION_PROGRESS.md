# Battle library progress

Through batch 074. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 7,300 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 7,350 |
| Missing | 2,350 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 7,300 |
| Approved in JSON | 0 |
| Pending in JSON | 7,350 |
| Audio generated | 0 |
| Terrestrial | 5450 / 7,800 |
| Aquatic | 1900 / 1,900 |
| Complete matchups | 735 |
| Partial matchups | 0 |
| Untouched matchups | 235 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 54.98 words. Delivery and timing still need listening tests.

## Completed expansion and future priorities

Batches 012–061 completed the previous 5,000 stories. Batches 062–066 added 500 stories and finished aquatic coverage. Batches 067–071 added 500 terrestrial stories. Batches 072–076 cover the next 500. Completed 3 of 5 batches with 200 stories remaining in this expansion. Next available batch is 075. No audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `075.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 44-98 · Maiasaura vs Giganotosaurus
- 97-98 · Suchomimus vs Giganotosaurus
- 96-165 · Baryonyx vs Troodon
- 8-107 · Parasaurolophus vs Utahraptor
- 44-95 · Maiasaura vs Megalosaurus
- 96-97 · Baryonyx vs Suchomimus
- 39-165 · Edmontosaurus vs Troodon
- 5-102 · Diplodocus vs Tarbosaurus
- 25-165 · Oviraptor vs Troodon
- 5-99 · Diplodocus vs Carcharodontosaurus

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
