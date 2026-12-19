# Battle library progress

Through batch 008. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 700 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 750 |
| Missing | 8,950 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 700 |
| Approved in JSON | 0 |
| Pending in JSON | 750 |
| Audio generated | 0 |
| Terrestrial | 520 / 7,800 |
| Aquatic | 230 / 1,900 |
| Complete matchups | 75 |
| Partial matchups | 0 |
| Untouched matchups | 895 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 54.75 words. Delivery and timing still need listening tests.

## Next generation run

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `009.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 1-99 · Tyrannosaurus Rex vs Carcharodontosaurus
- 2-5 · Triceratops vs Diplodocus
- 3-29 · Stegosaurus vs Styracosaurus
- 7-107 · Ankylosaurus vs Utahraptor
- 11-18 · Velociraptor vs Dilophosaurus
- 13-99 · Spinosaurus vs Carcharodontosaurus
- 24-25 · Therizinosaurus vs Oviraptor
- 159-166 · Liopleurodon vs Megalodon
- 115-153 · Bull Shark vs Mosasaurus
- 113-115 · Tiger Shark vs Bull Shark

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
