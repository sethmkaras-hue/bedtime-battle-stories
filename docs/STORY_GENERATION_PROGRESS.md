# Battle library progress

Through batch 006. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 500 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 550 |
| Missing | 9,150 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 500 |
| Approved in JSON | 0 |
| Pending in JSON | 550 |
| Audio generated | 0 |
| Terrestrial | 380 / 7,800 |
| Aquatic | 170 / 1,900 |
| Complete matchups | 55 |
| Partial matchups | 0 |
| Untouched matchups | 915 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 54.61 words. Delivery and timing still need listening tests.

## Next generation run

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `007.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 1-5 · Tyrannosaurus Rex vs Diplodocus
- 2-29 · Triceratops vs Styracosaurus
- 3-24 · Stegosaurus vs Therizinosaurus
- 7-16 · Ankylosaurus vs Carnotaurus
- 4-11 · Allosaurus vs Velociraptor
- 13-96 · Spinosaurus vs Baryonyx
- 24-107 · Therizinosaurus vs Utahraptor
- 112-166 · Whale Shark vs Megalodon
- 111-143 · Great White Shark vs Thresher Shark
- 153-158 · Mosasaurus vs Kronosaurus

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
