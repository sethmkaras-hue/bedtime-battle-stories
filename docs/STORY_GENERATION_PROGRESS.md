# Battle library progress

Through batch 045. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 4,400 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 4,450 |
| Missing | 5,250 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 4,400 |
| Approved in JSON | 0 |
| Pending in JSON | 4,450 |
| Audio generated | 0 |
| Terrestrial | 3110 / 7,800 |
| Aquatic | 1340 / 1,900 |
| Complete matchups | 445 |
| Partial matchups | 0 |
| Untouched matchups | 525 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 55.04 words. Delivery and timing still need listening tests.

## Next generation run

The current request spans batches 012–061 (5,000 new stories). Completed 34 of 50 batches and 3,400 new stories. Remaining in this run: 1,600 stories. Resume at batch 046, with no audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `046.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 4-27 · Allosaurus vs Protoceratops
- 5-17 · Diplodocus vs Ceratosaurus
- 6-18 · Brachiosaurus vs Dilophosaurus
- 8-20 · Parasaurolophus vs Compsognathus
- 9-14 · Apatosaurus vs Iguanodon
- 10-15 · Brontosaurus vs Pachycephalosaurus
- 12-21 · Deinonychus vs Gallimimus
- 112-142 · Whale Shark vs Goblin Shark
- 118-154 · Nurse Shark vs Tylosaurus
- 121-135 · Greenland Shark vs Lemon Shark

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
