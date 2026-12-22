# Battle library progress

Through batch 046. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 4,500 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 4,550 |
| Missing | 5,150 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 4,500 |
| Approved in JSON | 0 |
| Pending in JSON | 4,550 |
| Audio generated | 0 |
| Terrestrial | 3180 / 7,800 |
| Aquatic | 1370 / 1,900 |
| Complete matchups | 455 |
| Partial matchups | 0 |
| Untouched matchups | 515 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 55.02 words. Delivery and timing still need listening tests.

## Next generation run

The current request spans batches 012–061 (5,000 new stories). Completed 35 of 50 batches and 3,500 new stories. Remaining in this run: 1,500 stories. Resume at batch 047, with no audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `047.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 4-29 · Allosaurus vs Styracosaurus
- 5-20 · Diplodocus vs Compsognathus
- 6-21 · Brachiosaurus vs Gallimimus
- 8-18 · Parasaurolophus vs Dilophosaurus
- 9-15 · Apatosaurus vs Pachycephalosaurus
- 10-14 · Brontosaurus vs Iguanodon
- 12-17 · Deinonychus vs Ceratosaurus
- 112-143 · Whale Shark vs Thresher Shark
- 118-155 · Nurse Shark vs Plesiosaurus
- 121-142 · Greenland Shark vs Goblin Shark

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
