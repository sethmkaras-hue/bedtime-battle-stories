# Battle library progress

Through batch 038. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 3,700 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 3,750 |
| Missing | 5,950 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 3,700 |
| Approved in JSON | 0 |
| Pending in JSON | 3,750 |
| Audio generated | 0 |
| Terrestrial | 2620 / 7,800 |
| Aquatic | 1130 / 1,900 |
| Complete matchups | 375 |
| Partial matchups | 0 |
| Untouched matchups | 595 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 55.10 words. Delivery and timing still need listening tests.

## Next generation run

The current request spans batches 012–061 (5,000 new stories). Completed 27 of 50 batches and 2,700 new stories. Remaining in this run: 2,300 stories. Resume at batch 039, with no audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `039.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 4-8 · Allosaurus vs Parasaurolophus
- 5-6 · Diplodocus vs Brachiosaurus
- 7-20 · Ankylosaurus vs Compsognathus
- 9-10 · Apatosaurus vs Brontosaurus
- 11-165 · Velociraptor vs Troodon
- 12-14 · Deinonychus vs Iguanodon
- 15-16 · Pachycephalosaurus vs Carnotaurus
- 112-115 · Whale Shark vs Bull Shark
- 116-135 · Blue Shark vs Lemon Shark
- 117-131 · Shortfin Mako Shark vs Blacktip Reef Shark

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
