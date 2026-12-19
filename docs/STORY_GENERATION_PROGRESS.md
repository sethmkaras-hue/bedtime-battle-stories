# Battle library progress

Through batch 014. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 1,300 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 1,350 |
| Missing | 8,350 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 1,300 |
| Approved in JSON | 0 |
| Pending in JSON | 1,350 |
| Audio generated | 0 |
| Terrestrial | 940 / 7,800 |
| Aquatic | 410 / 1,900 |
| Complete matchups | 135 |
| Partial matchups | 0 |
| Untouched matchups | 835 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 55.14 words. Delivery and timing still need listening tests.

## Next generation run

The current request spans batches 012–061 (5,000 new stories). Completed 3 of 50 batches and 300 new stories. Remaining in this run: 4,700 stories. Resume at batch 015, with no audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `015.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 1-12 · Tyrannosaurus Rex vs Deinonychus
- 2-9 · Triceratops vs Apatosaurus
- 3-12 · Stegosaurus vs Deinonychus
- 7-14 · Ankylosaurus vs Iguanodon
- 11-96 · Velociraptor vs Baryonyx
- 13-15 · Spinosaurus vs Pachycephalosaurus
- 16-25 · Carnotaurus vs Oviraptor
- 111-121 · Great White Shark vs Greenland Shark
- 116-153 · Blue Shark vs Mosasaurus
- 118-166 · Nurse Shark vs Megalodon

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
