# Battle library progress

Through batch 089. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 8,800 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 8,850 |
| Missing | 850 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 8,800 |
| Approved in JSON | 0 |
| Pending in JSON | 8,850 |
| Audio generated | 0 |
| Terrestrial | 6950 / 7,800 |
| Aquatic | 1900 / 1,900 |
| Complete matchups | 885 |
| Partial matchups | 0 |
| Untouched matchups | 85 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 54.82 words. Delivery and timing still need listening tests.

## Completed expansion and future priorities

Batches 012–061 completed the previous 5,000 stories. Batches 062–066 added 500 stories and finished aquatic coverage. Batches 067–071 added 500 terrestrial stories. Batches 072–076 added 500 more. Batches 077–080 added 400 terrestrial stories. Batches 081–085 added 500 terrestrial stories. Current request covers batches 086–090. Completed 4 of 5 batches, with 100 stories remaining in this request. Next available batch is 090. No audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `090.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 12-165 · Deinonychus vs Troodon
- 15-58 · Pachycephalosaurus vs Kentrosaurus
- 20-103 · Compsognathus vs Albertosaurus
- 24-102 · Therizinosaurus vs Tarbosaurus
- 27-107 · Protoceratops vs Utahraptor
- 29-98 · Styracosaurus vs Giganotosaurus
- 40-97 · Corythosaurus vs Suchomimus
- 58-99 · Kentrosaurus vs Carcharodontosaurus
- 74-98 · Dreadnoughtus vs Giganotosaurus
- 96-103 · Baryonyx vs Albertosaurus

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
