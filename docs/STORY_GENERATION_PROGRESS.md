# Battle library progress

Through batch 003. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 200 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 250 |
| Missing | 9,450 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 200 |
| Approved in JSON | 0 |
| Pending in JSON | 250 |
| Audio generated | 0 |
| Terrestrial | 170 / 7,800 |
| Aquatic | 80 / 1,900 |
| Complete matchups | 25 |
| Partial matchups | 0 |
| Untouched matchups | 945 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 54.16 words. Delivery and timing still need listening tests.

## Next generation run

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `004.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 1-16 · Tyrannosaurus Rex vs Carnotaurus
- 1-24 · Tyrannosaurus Rex vs Therizinosaurus
- 2-7 · Triceratops vs Ankylosaurus
- 2-98 · Triceratops vs Giganotosaurus
- 3-7 · Stegosaurus vs Ankylosaurus
- 11-13 · Velociraptor vs Spinosaurus
- 13-98 · Spinosaurus vs Giganotosaurus
- 115-166 · Bull Shark vs Megalodon
- 111-154 · Great White Shark vs Tylosaurus
- 113-153 · Tiger Shark vs Mosasaurus

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
