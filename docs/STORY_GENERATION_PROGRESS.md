# Battle library progress

Through batch 048. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 4,700 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 4,750 |
| Missing | 4,950 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 4,700 |
| Approved in JSON | 0 |
| Pending in JSON | 4,750 |
| Audio generated | 0 |
| Terrestrial | 3320 / 7,800 |
| Aquatic | 1430 / 1,900 |
| Complete matchups | 475 |
| Partial matchups | 0 |
| Untouched matchups | 495 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 55.02 words. Delivery and timing still need listening tests.

## Next generation run

The current request spans batches 012–061 (5,000 new stories). Completed 37 of 50 batches and 3,700 new stories. Remaining in this run: 1,300 stories. Resume at batch 049, with no audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `049.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 4-40 · Allosaurus vs Corythosaurus
- 5-24 · Diplodocus vs Therizinosaurus
- 6-25 · Brachiosaurus vs Oviraptor
- 8-21 · Parasaurolophus vs Gallimimus
- 9-27 · Apatosaurus vs Protoceratops
- 10-17 · Brontosaurus vs Ceratosaurus
- 12-20 · Deinonychus vs Compsognathus
- 112-154 · Whale Shark vs Tylosaurus
- 118-159 · Nurse Shark vs Liopleurodon
- 121-155 · Greenland Shark vs Plesiosaurus

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
