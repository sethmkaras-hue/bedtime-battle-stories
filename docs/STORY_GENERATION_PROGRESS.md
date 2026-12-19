# Battle library progress

Through batch 007. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 600 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 650 |
| Missing | 9,050 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 600 |
| Approved in JSON | 0 |
| Pending in JSON | 650 |
| Audio generated | 0 |
| Terrestrial | 450 / 7,800 |
| Aquatic | 200 / 1,900 |
| Complete matchups | 65 |
| Partial matchups | 0 |
| Untouched matchups | 905 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 54.68 words. Delivery and timing still need listening tests.

## Next generation run

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `008.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 1-107 · Tyrannosaurus Rex vs Utahraptor
- 2-6 · Triceratops vs Brachiosaurus
- 3-4 · Stegosaurus vs Allosaurus
- 7-29 · Ankylosaurus vs Styracosaurus
- 11-12 · Velociraptor vs Deinonychus
- 13-97 · Spinosaurus vs Suchomimus
- 16-103 · Carnotaurus vs Albertosaurus
- 117-166 · Shortfin Mako Shark vs Megalodon
- 143-153 · Thresher Shark vs Mosasaurus
- 111-114 · Great White Shark vs Great Hammerhead Shark

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
