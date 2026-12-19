# Battle library progress

Through batch 016. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 1,500 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 1,550 |
| Missing | 8,150 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 1,500 |
| Approved in JSON | 0 |
| Pending in JSON | 1,550 |
| Audio generated | 0 |
| Terrestrial | 1080 / 7,800 |
| Aquatic | 470 / 1,900 |
| Complete matchups | 155 |
| Partial matchups | 0 |
| Untouched matchups | 815 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 55.35 words. Delivery and timing still need listening tests.

## Next generation run

The current request spans batches 012–061 (5,000 new stories). Completed 5 of 50 batches and 500 new stories. Remaining in this run: 4,500 stories. Resume at batch 017, with no audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `017.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 1-29 · Tyrannosaurus Rex vs Styracosaurus
- 2-12 · Triceratops vs Deinonychus
- 3-15 · Stegosaurus vs Pachycephalosaurus
- 7-9 · Ankylosaurus vs Apatosaurus
- 11-58 · Velociraptor vs Kentrosaurus
- 13-103 · Spinosaurus vs Albertosaurus
- 14-16 · Iguanodon vs Carnotaurus
- 111-142 · Great White Shark vs Goblin Shark
- 117-153 · Shortfin Mako Shark vs Mosasaurus
- 131-166 · Blacktip Reef Shark vs Megalodon

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
