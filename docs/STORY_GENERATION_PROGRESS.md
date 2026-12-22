# Battle library progress

Through batch 033. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 3,200 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 3,250 |
| Missing | 6,450 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 3,200 |
| Approved in JSON | 0 |
| Pending in JSON | 3,250 |
| Audio generated | 0 |
| Terrestrial | 2270 / 7,800 |
| Aquatic | 980 / 1,900 |
| Complete matchups | 325 |
| Partial matchups | 0 |
| Untouched matchups | 645 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 55.22 words. Delivery and timing still need listening tests.

## Next generation run

The current request spans batches 012–061 (5,000 new stories). Completed 22 of 50 batches and 2,200 new stories. Remaining in this run: 2,800 stories. Resume at batch 034, with no audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `034.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 1-165 · Tyrannosaurus Rex vs Troodon
- 2-74 · Triceratops vs Dreadnoughtus
- 3-97 · Stegosaurus vs Suchomimus
- 4-15 · Allosaurus vs Pachycephalosaurus
- 5-16 · Diplodocus vs Carnotaurus
- 6-107 · Brachiosaurus vs Utahraptor
- 9-13 · Apatosaurus vs Spinosaurus
- 117-158 · Shortfin Mako Shark vs Kronosaurus
- 118-131 · Nurse Shark vs Blacktip Reef Shark
- 121-166 · Greenland Shark vs Megalodon

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
