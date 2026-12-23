# Battle library progress

Through batch 062. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 6,100 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 6,150 |
| Missing | 3,550 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 6,100 |
| Approved in JSON | 0 |
| Pending in JSON | 6,150 |
| Audio generated | 0 |
| Terrestrial | 4300 / 7,800 |
| Aquatic | 1850 / 1,900 |
| Complete matchups | 615 |
| Partial matchups | 0 |
| Untouched matchups | 355 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 54.99 words. Delivery and timing still need listening tests.

## Completed expansion and future priorities

Batches 012–061 completed the previous 5,000 stories. Batches 062–066 add 500 stories. Completed 1 of 5 batches with 400 stories remaining in this expansion. Next available batch is 063. No audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `063.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 15-103 · Pachycephalosaurus vs Albertosaurus
- 14-103 · Iguanodon vs Albertosaurus
- 15-98 · Pachycephalosaurus vs Giganotosaurus
- 17-25 · Ceratosaurus vs Oviraptor
- 17-102 · Ceratosaurus vs Tarbosaurus
- 18-98 · Dilophosaurus vs Giganotosaurus
- 20-29 · Compsognathus vs Styracosaurus
- 21-39 · Gallimimus vs Edmontosaurus
- 143-167 · Thresher Shark vs Sawshark
- 155-167 · Plesiosaurus vs Sawshark

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
