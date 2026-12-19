# Battle library progress

Through batch 011. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 1,000 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 1,050 |
| Missing | 8,650 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 1,000 |
| Approved in JSON | 0 |
| Pending in JSON | 1,050 |
| Audio generated | 0 |
| Terrestrial | 730 / 7,800 |
| Aquatic | 320 / 1,900 |
| Complete matchups | 105 |
| Partial matchups | 0 |
| Untouched matchups | 865 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 54.86 words. Delivery and timing still need listening tests.

## Next generation run

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `012.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 1-102 · Tyrannosaurus Rex vs Tarbosaurus
- 2-14 · Triceratops vs Iguanodon
- 3-58 · Stegosaurus vs Kentrosaurus
- 7-96 · Ankylosaurus vs Baryonyx
- 11-25 · Velociraptor vs Oviraptor
- 13-102 · Spinosaurus vs Tarbosaurus
- 16-29 · Carnotaurus vs Styracosaurus
- 111-155 · Great White Shark vs Plesiosaurus
- 142-153 · Goblin Shark vs Mosasaurus
- 115-117 · Bull Shark vs Shortfin Mako Shark

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
