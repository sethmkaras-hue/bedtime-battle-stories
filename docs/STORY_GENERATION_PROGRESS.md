# Battle library progress

Through batch 040. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 3,900 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 3,950 |
| Missing | 5,750 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 3,900 |
| Approved in JSON | 0 |
| Pending in JSON | 3,950 |
| Audio generated | 0 |
| Terrestrial | 2760 / 7,800 |
| Aquatic | 1190 / 1,900 |
| Complete matchups | 395 |
| Partial matchups | 0 |
| Untouched matchups | 575 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 55.08 words. Delivery and timing still need listening tests.

## Next generation run

The current request spans batches 012–061 (5,000 new stories). Completed 29 of 50 batches and 2,900 new stories. Remaining in this run: 2,100 stories. Resume at batch 041, with no audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `041.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 4-10 · Allosaurus vs Brontosaurus
- 5-9 · Diplodocus vs Apatosaurus
- 6-8 · Brachiosaurus vs Parasaurolophus
- 12-16 · Deinonychus vs Carnotaurus
- 13-165 · Spinosaurus vs Troodon
- 14-20 · Iguanodon vs Compsognathus
- 15-17 · Pachycephalosaurus vs Ceratosaurus
- 112-117 · Whale Shark vs Shortfin Mako Shark
- 116-142 · Blue Shark vs Goblin Shark
- 118-143 · Nurse Shark vs Thresher Shark

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
