# Battle library progress

Through batch 010. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 900 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 950 |
| Missing | 8,750 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 900 |
| Approved in JSON | 0 |
| Pending in JSON | 950 |
| Audio generated | 0 |
| Terrestrial | 660 / 7,800 |
| Aquatic | 290 / 1,900 |
| Complete matchups | 95 |
| Partial matchups | 0 |
| Untouched matchups | 875 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 54.81 words. Delivery and timing still need listening tests.

## Next generation run

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `011.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 1-72 · Tyrannosaurus Rex vs Argentinosaurus
- 2-8 · Triceratops vs Parasaurolophus
- 3-5 · Stegosaurus vs Diplodocus
- 7-99 · Ankylosaurus vs Carcharodontosaurus
- 11-27 · Velociraptor vs Protoceratops
- 13-18 · Spinosaurus vs Dilophosaurus
- 16-107 · Carnotaurus vs Utahraptor
- 111-158 · Great White Shark vs Kronosaurus
- 153-167 · Mosasaurus vs Sawshark
- 114-115 · Great Hammerhead Shark vs Bull Shark

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
