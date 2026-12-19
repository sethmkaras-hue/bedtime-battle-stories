# Battle library progress

Through batch 015. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 1,400 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 1,450 |
| Missing | 8,250 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 1,400 |
| Approved in JSON | 0 |
| Pending in JSON | 1,450 |
| Audio generated | 0 |
| Terrestrial | 1010 / 7,800 |
| Aquatic | 440 / 1,900 |
| Complete matchups | 145 |
| Partial matchups | 0 |
| Untouched matchups | 825 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 55.25 words. Delivery and timing still need listening tests.

## Next generation run

The current request spans batches 012–061 (5,000 new stories). Completed 4 of 50 batches and 400 new stories. Remaining in this run: 4,600 stories. Resume at batch 016, with no audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `016.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 1-17 · Tyrannosaurus Rex vs Ceratosaurus
- 2-25 · Triceratops vs Oviraptor
- 3-9 · Stegosaurus vs Apatosaurus
- 7-25 · Ankylosaurus vs Oviraptor
- 11-15 · Velociraptor vs Pachycephalosaurus
- 13-29 · Spinosaurus vs Styracosaurus
- 16-96 · Carnotaurus vs Baryonyx
- 111-135 · Great White Shark vs Lemon Shark
- 118-153 · Nurse Shark vs Mosasaurus
- 142-166 · Goblin Shark vs Megalodon

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
