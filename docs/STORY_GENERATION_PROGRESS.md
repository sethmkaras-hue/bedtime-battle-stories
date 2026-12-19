# Battle library progress

Through batch 012. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 1,100 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 1,150 |
| Missing | 8,550 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 1,100 |
| Approved in JSON | 0 |
| Pending in JSON | 1,150 |
| Audio generated | 0 |
| Terrestrial | 800 / 7,800 |
| Aquatic | 350 / 1,900 |
| Complete matchups | 115 |
| Partial matchups | 0 |
| Untouched matchups | 855 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 54.94 words. Delivery and timing still need listening tests.

## Next generation run

The current request spans batches 012–061 (5,000 new stories). Completed 1 of 50 batches and 100 new stories. Remaining in this run: 4,900 stories. Resume at batch 013, with no audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `013.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 1-8 · Tyrannosaurus Rex vs Parasaurolophus
- 2-17 · Triceratops vs Ceratosaurus
- 3-14 · Stegosaurus vs Iguanodon
- 7-15 · Ankylosaurus vs Pachycephalosaurus
- 11-107 · Velociraptor vs Utahraptor
- 13-25 · Spinosaurus vs Oviraptor
- 16-21 · Carnotaurus vs Gallimimus
- 111-118 · Great White Shark vs Nurse Shark
- 135-153 · Lemon Shark vs Mosasaurus
- 116-166 · Blue Shark vs Megalodon

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
