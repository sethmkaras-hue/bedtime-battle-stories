# Battle library progress

Through batch 039. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 3,800 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 3,850 |
| Missing | 5,850 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 3,800 |
| Approved in JSON | 0 |
| Pending in JSON | 3,850 |
| Audio generated | 0 |
| Terrestrial | 2690 / 7,800 |
| Aquatic | 1160 / 1,900 |
| Complete matchups | 385 |
| Partial matchups | 0 |
| Untouched matchups | 585 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 55.08 words. Delivery and timing still need listening tests.

## Next generation run

The current request spans batches 012–061 (5,000 new stories). Completed 28 of 50 batches and 2,800 new stories. Remaining in this run: 2,200 stories. Resume at batch 040, with no audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `040.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 4-9 · Allosaurus vs Apatosaurus
- 5-8 · Diplodocus vs Parasaurolophus
- 6-10 · Brachiosaurus vs Brontosaurus
- 7-165 · Ankylosaurus vs Troodon
- 12-15 · Deinonychus vs Pachycephalosaurus
- 14-18 · Iguanodon vs Dilophosaurus
- 16-20 · Carnotaurus vs Compsognathus
- 112-116 · Whale Shark vs Blue Shark
- 117-135 · Shortfin Mako Shark vs Lemon Shark
- 118-121 · Nurse Shark vs Greenland Shark

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
