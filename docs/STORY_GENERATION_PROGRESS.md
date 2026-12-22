# Battle library progress

Through batch 049. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 4,800 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 4,850 |
| Missing | 4,850 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 4,800 |
| Approved in JSON | 0 |
| Pending in JSON | 4,850 |
| Audio generated | 0 |
| Terrestrial | 3390 / 7,800 |
| Aquatic | 1460 / 1,900 |
| Complete matchups | 485 |
| Partial matchups | 0 |
| Untouched matchups | 485 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 55.01 words. Delivery and timing still need listening tests.

## Next generation run

The current request spans batches 012–061 (5,000 new stories). Completed 38 of 50 batches and 3,800 new stories. Remaining in this run: 1,200 stories. Resume at batch 050, with no audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `050.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 4-44 · Allosaurus vs Maiasaura
- 5-25 · Diplodocus vs Oviraptor
- 6-24 · Brachiosaurus vs Therizinosaurus
- 8-27 · Parasaurolophus vs Protoceratops
- 9-21 · Apatosaurus vs Gallimimus
- 10-20 · Brontosaurus vs Compsognathus
- 12-29 · Deinonychus vs Styracosaurus
- 112-155 · Whale Shark vs Plesiosaurus
- 121-158 · Greenland Shark vs Kronosaurus
- 131-135 · Blacktip Reef Shark vs Lemon Shark

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
