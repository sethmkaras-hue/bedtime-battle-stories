# Battle library progress

Through batch 064. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 6,300 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 6,350 |
| Missing | 3,350 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 6,300 |
| Approved in JSON | 0 |
| Pending in JSON | 6,350 |
| Audio generated | 0 |
| Terrestrial | 4470 / 7,800 |
| Aquatic | 1880 / 1,900 |
| Complete matchups | 635 |
| Partial matchups | 0 |
| Untouched matchups | 335 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 54.98 words. Delivery and timing still need listening tests.

## Completed expansion and future priorities

Batches 012–061 completed the previous 5,000 stories. Batches 062–066 add 500 stories. Completed 3 of 5 batches with 200 stories remaining in this expansion. Next available batch is 065. No audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `065.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 17-39 · Ceratosaurus vs Edmontosaurus
- 14-72 · Iguanodon vs Argentinosaurus
- 15-27 · Pachycephalosaurus vs Protoceratops
- 17-97 · Ceratosaurus vs Suchomimus
- 17-74 · Ceratosaurus vs Dreadnoughtus
- 18-25 · Dilophosaurus vs Oviraptor
- 20-100 · Compsognathus vs Acrocanthosaurus
- 21-102 · Gallimimus vs Tarbosaurus
- 24-165 · Therizinosaurus vs Troodon
- 159-167 · Liopleurodon vs Sawshark

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
