# Battle library progress

Through batch 037. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 3,600 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 3,650 |
| Missing | 6,050 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 3,600 |
| Approved in JSON | 0 |
| Pending in JSON | 3,650 |
| Audio generated | 0 |
| Terrestrial | 2550 / 7,800 |
| Aquatic | 1100 / 1,900 |
| Complete matchups | 365 |
| Partial matchups | 0 |
| Untouched matchups | 605 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 55.11 words. Delivery and timing still need listening tests.

## Next generation run

The current request spans batches 012–061 (5,000 new stories). Completed 26 of 50 batches and 2,600 new stories. Remaining in this run: 2,400 stories. Resume at batch 038, with no audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `038.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 3-165 · Stegosaurus vs Troodon
- 4-6 · Allosaurus vs Brachiosaurus
- 5-7 · Diplodocus vs Ankylosaurus
- 8-10 · Parasaurolophus vs Brontosaurus
- 9-12 · Apatosaurus vs Deinonychus
- 13-20 · Spinosaurus vs Compsognathus
- 14-17 · Iguanodon vs Ceratosaurus
- 112-114 · Whale Shark vs Great Hammerhead Shark
- 116-131 · Blue Shark vs Blacktip Reef Shark
- 117-121 · Shortfin Mako Shark vs Greenland Shark

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
