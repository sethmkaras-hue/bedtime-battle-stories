# Battle library progress

Through batch 004. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 300 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 350 |
| Missing | 9,350 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 300 |
| Approved in JSON | 0 |
| Pending in JSON | 350 |
| Audio generated | 0 |
| Terrestrial | 240 / 7,800 |
| Aquatic | 110 / 1,900 |
| Complete matchups | 35 |
| Partial matchups | 0 |
| Untouched matchups | 935 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 54.46 words. Delivery and timing still need listening tests.

## Next generation run

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `005.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 1-4 · Tyrannosaurus Rex vs Allosaurus
- 2-16 · Triceratops vs Carnotaurus
- 3-98 · Stegosaurus vs Giganotosaurus
- 7-11 · Ankylosaurus vs Velociraptor
- 13-24 · Spinosaurus vs Therizinosaurus
- 16-98 · Carnotaurus vs Giganotosaurus
- 11-24 · Velociraptor vs Therizinosaurus
- 114-166 · Great Hammerhead Shark vs Megalodon
- 153-159 · Mosasaurus vs Liopleurodon
- 111-117 · Great White Shark vs Shortfin Mako Shark

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
