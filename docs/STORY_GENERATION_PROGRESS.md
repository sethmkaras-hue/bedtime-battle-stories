# Battle library progress

Through batch 036. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 3,500 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 3,550 |
| Missing | 6,150 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 3,500 |
| Approved in JSON | 0 |
| Pending in JSON | 3,550 |
| Audio generated | 0 |
| Terrestrial | 2480 / 7,800 |
| Aquatic | 1070 / 1,900 |
| Complete matchups | 355 |
| Partial matchups | 0 |
| Untouched matchups | 615 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 55.14 words. Delivery and timing still need listening tests.

## Next generation run

The current request spans batches 012–061 (5,000 new stories). Completed 25 of 50 batches and 2,500 new stories. Remaining in this run: 2,500 stories. Resume at batch 037, with no audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `037.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 3-20 · Stegosaurus vs Compsognathus
- 4-5 · Allosaurus vs Diplodocus
- 6-7 · Brachiosaurus vs Ankylosaurus
- 8-9 · Parasaurolophus vs Apatosaurus
- 10-11 · Brontosaurus vs Velociraptor
- 12-13 · Deinonychus vs Spinosaurus
- 14-15 · Iguanodon vs Pachycephalosaurus
- 112-113 · Whale Shark vs Tiger Shark
- 116-121 · Blue Shark vs Greenland Shark
- 117-118 · Shortfin Mako Shark vs Nurse Shark

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
