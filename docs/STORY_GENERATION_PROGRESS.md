# Battle library progress

Through batch 042. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 4,100 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 4,150 |
| Missing | 5,550 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 4,100 |
| Approved in JSON | 0 |
| Pending in JSON | 4,150 |
| Audio generated | 0 |
| Terrestrial | 2900 / 7,800 |
| Aquatic | 1250 / 1,900 |
| Complete matchups | 415 |
| Partial matchups | 0 |
| Untouched matchups | 555 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 55.04 words. Delivery and timing still need listening tests.

## Next generation run

The current request spans batches 012–061 (5,000 new stories). Completed 31 of 50 batches and 3,100 new stories. Remaining in this run: 1,900 stories. Resume at batch 043, with no audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `043.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 4-20 · Allosaurus vs Compsognathus
- 5-12 · Diplodocus vs Deinonychus
- 6-14 · Brachiosaurus vs Iguanodon
- 8-15 · Parasaurolophus vs Pachycephalosaurus
- 9-16 · Apatosaurus vs Carnotaurus
- 10-13 · Brontosaurus vs Spinosaurus
- 17-18 · Ceratosaurus vs Dilophosaurus
- 112-121 · Whale Shark vs Greenland Shark
- 116-158 · Blue Shark vs Kronosaurus
- 117-154 · Shortfin Mako Shark vs Tylosaurus

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
