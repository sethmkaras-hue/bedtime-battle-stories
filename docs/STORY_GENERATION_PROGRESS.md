# Battle library progress

Through batch 043. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 4,200 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 4,250 |
| Missing | 5,450 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 4,200 |
| Approved in JSON | 0 |
| Pending in JSON | 4,250 |
| Audio generated | 0 |
| Terrestrial | 2970 / 7,800 |
| Aquatic | 1280 / 1,900 |
| Complete matchups | 425 |
| Partial matchups | 0 |
| Untouched matchups | 545 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 55.03 words. Delivery and timing still need listening tests.

## Next generation run

The current request spans batches 012–061 (5,000 new stories). Completed 32 of 50 batches and 3,200 new stories. Remaining in this run: 1,800 stories. Resume at batch 044, with no audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `044.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 4-21 · Allosaurus vs Gallimimus
- 5-14 · Diplodocus vs Iguanodon
- 6-15 · Brachiosaurus vs Pachycephalosaurus
- 8-17 · Parasaurolophus vs Ceratosaurus
- 9-18 · Apatosaurus vs Dilophosaurus
- 10-12 · Brontosaurus vs Deinonychus
- 20-24 · Compsognathus vs Therizinosaurus
- 112-131 · Whale Shark vs Blacktip Reef Shark
- 116-167 · Blue Shark vs Sawshark
- 117-159 · Shortfin Mako Shark vs Liopleurodon

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
