# Battle library progress

Through batch 005. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 400 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 450 |
| Missing | 9,250 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 400 |
| Approved in JSON | 0 |
| Pending in JSON | 450 |
| Audio generated | 0 |
| Terrestrial | 310 / 7,800 |
| Aquatic | 140 / 1,900 |
| Complete matchups | 45 |
| Partial matchups | 0 |
| Untouched matchups | 925 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 54.56 words. Delivery and timing still need listening tests.

## Next generation run

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `006.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 1-6 · Tyrannosaurus Rex vs Brachiosaurus
- 2-24 · Triceratops vs Therizinosaurus
- 3-16 · Stegosaurus vs Carnotaurus
- 7-24 · Ankylosaurus vs Therizinosaurus
- 11-98 · Velociraptor vs Giganotosaurus
- 13-16 · Spinosaurus vs Carnotaurus
- 2-4 · Triceratops vs Allosaurus
- 154-166 · Tylosaurus vs Megalodon
- 111-159 · Great White Shark vs Liopleurodon
- 114-153 · Great Hammerhead Shark vs Mosasaurus

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
