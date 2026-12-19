# Battle library progress

Through batch 009. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 800 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 850 |
| Missing | 8,850 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 800 |
| Approved in JSON | 0 |
| Pending in JSON | 850 |
| Audio generated | 0 |
| Terrestrial | 590 / 7,800 |
| Aquatic | 260 / 1,900 |
| Complete matchups | 85 |
| Partial matchups | 0 |
| Untouched matchups | 885 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 54.77 words. Delivery and timing still need listening tests.

## Next generation run

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `010.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 1-15 · Tyrannosaurus Rex vs Pachycephalosaurus
- 2-107 · Triceratops vs Utahraptor
- 3-6 · Stegosaurus vs Brachiosaurus
- 7-58 · Ankylosaurus vs Kentrosaurus
- 11-21 · Velociraptor vs Gallimimus
- 13-107 · Spinosaurus vs Utahraptor
- 16-17 · Carnotaurus vs Ceratosaurus
- 111-112 · Great White Shark vs Whale Shark
- 153-155 · Mosasaurus vs Plesiosaurus
- 143-166 · Thresher Shark vs Megalodon

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
