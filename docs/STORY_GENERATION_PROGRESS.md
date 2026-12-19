# Battle library progress

Through batch 002. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 100 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 150 |
| Missing | 9,550 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 100 |
| Approved in JSON | 0 |
| Pending in JSON | 150 |
| Audio generated | 0 |
| Terrestrial | 100 / 7,800 |
| Aquatic | 50 / 1,900 |
| Complete matchups | 15 |
| Partial matchups | 0 |
| Untouched matchups | 955 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 53.98 words. Delivery and timing still need listening tests.

## Next generation run

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `003.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 1-3 · Tyrannosaurus Rex vs Stegosaurus
- 1-11 · Tyrannosaurus Rex vs Velociraptor
- 2-13 · Triceratops vs Spinosaurus
- 7-98 · Ankylosaurus vs Giganotosaurus
- 16-24 · Carnotaurus vs Therizinosaurus
- 3-11 · Stegosaurus vs Velociraptor
- 7-13 · Ankylosaurus vs Spinosaurus
- 113-166 · Tiger Shark vs Megalodon
- 153-154 · Mosasaurus vs Tylosaurus
- 111-115 · Great White Shark vs Bull Shark

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
