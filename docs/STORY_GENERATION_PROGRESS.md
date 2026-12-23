# Battle library progress

Through batch 063. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 6,200 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 6,250 |
| Missing | 3,450 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 6,200 |
| Approved in JSON | 0 |
| Pending in JSON | 6,250 |
| Audio generated | 0 |
| Terrestrial | 4380 / 7,800 |
| Aquatic | 1870 / 1,900 |
| Complete matchups | 625 |
| Partial matchups | 0 |
| Untouched matchups | 345 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 54.98 words. Delivery and timing still need listening tests.

## Completed expansion and future priorities

Batches 012–061 completed the previous 5,000 stories. Batches 062–066 add 500 stories. Completed 2 of 5 batches with 300 stories remaining in this expansion. Next available batch is 064. No audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `064.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 17-21 · Ceratosaurus vs Gallimimus
- 14-27 · Iguanodon vs Protoceratops
- 15-165 · Pachycephalosaurus vs Troodon
- 17-44 · Ceratosaurus vs Maiasaura
- 17-95 · Ceratosaurus vs Megalosaurus
- 18-107 · Dilophosaurus vs Utahraptor
- 20-74 · Compsognathus vs Dreadnoughtus
- 21-95 · Gallimimus vs Megalosaurus
- 24-95 · Therizinosaurus vs Megalosaurus
- 158-166 · Kronosaurus vs Megalodon

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
