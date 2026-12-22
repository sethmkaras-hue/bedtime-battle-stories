# Battle library progress

Through batch 041. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 4,000 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 4,050 |
| Missing | 5,650 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 4,000 |
| Approved in JSON | 0 |
| Pending in JSON | 4,050 |
| Audio generated | 0 |
| Terrestrial | 2830 / 7,800 |
| Aquatic | 1220 / 1,900 |
| Complete matchups | 405 |
| Partial matchups | 0 |
| Untouched matchups | 565 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 55.06 words. Delivery and timing still need listening tests.

## Next generation run

The current request spans batches 012–061 (5,000 new stories). Completed 30 of 50 batches and 3,000 new stories. Remaining in this run: 2,000 stories. Resume at batch 042, with no audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `042.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 4-18 · Allosaurus vs Dilophosaurus
- 5-10 · Diplodocus vs Brontosaurus
- 6-9 · Brachiosaurus vs Apatosaurus
- 8-12 · Parasaurolophus vs Deinonychus
- 14-21 · Iguanodon vs Gallimimus
- 15-20 · Pachycephalosaurus vs Compsognathus
- 16-165 · Carnotaurus vs Troodon
- 112-118 · Whale Shark vs Nurse Shark
- 116-155 · Blue Shark vs Plesiosaurus
- 117-142 · Shortfin Mako Shark vs Goblin Shark

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
