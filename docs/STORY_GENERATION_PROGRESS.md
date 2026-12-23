# Battle library progress

Through batch 065. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 6,400 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 6,450 |
| Missing | 3,250 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 6,400 |
| Approved in JSON | 0 |
| Pending in JSON | 6,450 |
| Audio generated | 0 |
| Terrestrial | 4560 / 7,800 |
| Aquatic | 1890 / 1,900 |
| Complete matchups | 645 |
| Partial matchups | 0 |
| Untouched matchups | 325 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 54.97 words. Delivery and timing still need listening tests.

## Completed expansion and future priorities

Batches 012–061 completed the previous 5,000 stories. Batches 062–066 add 500 stories. Completed 4 of 5 batches with 100 stories remaining in this expansion. Next available batch is 066. No audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `066.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 17-96 · Ceratosaurus vs Baryonyx
- 14-99 · Iguanodon vs Carcharodontosaurus
- 15-72 · Pachycephalosaurus vs Argentinosaurus
- 17-165 · Ceratosaurus vs Troodon
- 17-107 · Ceratosaurus vs Utahraptor
- 18-58 · Dilophosaurus vs Kentrosaurus
- 20-25 · Compsognathus vs Oviraptor
- 21-27 · Gallimimus vs Protoceratops
- 24-72 · Therizinosaurus vs Argentinosaurus
- 166-167 · Megalodon vs Sawshark

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
