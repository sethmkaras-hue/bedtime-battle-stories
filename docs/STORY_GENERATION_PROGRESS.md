# Battle library progress

Through batch 044. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 4,300 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 4,350 |
| Missing | 5,350 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 4,300 |
| Approved in JSON | 0 |
| Pending in JSON | 4,350 |
| Audio generated | 0 |
| Terrestrial | 3040 / 7,800 |
| Aquatic | 1310 / 1,900 |
| Complete matchups | 435 |
| Partial matchups | 0 |
| Untouched matchups | 535 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 55.03 words. Delivery and timing still need listening tests.

## Next generation run

The current request spans batches 012–061 (5,000 new stories). Completed 33 of 50 batches and 3,300 new stories. Remaining in this run: 1,700 stories. Resume at batch 045, with no audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `045.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 4-25 · Allosaurus vs Oviraptor
- 5-15 · Diplodocus vs Pachycephalosaurus
- 6-17 · Brachiosaurus vs Ceratosaurus
- 8-14 · Parasaurolophus vs Iguanodon
- 9-20 · Apatosaurus vs Compsognathus
- 10-16 · Brontosaurus vs Carnotaurus
- 12-18 · Deinonychus vs Dilophosaurus
- 112-135 · Whale Shark vs Lemon Shark
- 118-142 · Nurse Shark vs Goblin Shark
- 121-131 · Greenland Shark vs Blacktip Reef Shark

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
