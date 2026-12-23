# Battle library progress

Through batch 056. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 5,500 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 5,550 |
| Missing | 4,150 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 5,500 |
| Approved in JSON | 0 |
| Pending in JSON | 5,550 |
| Audio generated | 0 |
| Terrestrial | 3880 / 7,800 |
| Aquatic | 1670 / 1,900 |
| Complete matchups | 555 |
| Partial matchups | 0 |
| Untouched matchups | 415 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 55.00 words. Delivery and timing still need listening tests.

## Next generation run

The current request spans batches 012–061 (5,000 new stories). Completed 45 of 50 batches and 4,500 new stories. Remaining in this run: 500 stories. Resume at batch 057, with no audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `057.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 4-98 · Allosaurus vs Giganotosaurus
- 5-74 · Diplodocus vs Dreadnoughtus
- 6-95 · Brachiosaurus vs Megalosaurus
- 8-96 · Parasaurolophus vs Baryonyx
- 9-96 · Apatosaurus vs Baryonyx
- 10-40 · Brontosaurus vs Corythosaurus
- 12-72 · Deinonychus vs Argentinosaurus
- 131-167 · Blacktip Reef Shark vs Sawshark
- 135-158 · Lemon Shark vs Kronosaurus
- 142-155 · Goblin Shark vs Plesiosaurus

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
