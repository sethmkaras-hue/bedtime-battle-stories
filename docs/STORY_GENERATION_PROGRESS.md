# Battle library progress

Through batch 017. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 1,600 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 1,650 |
| Missing | 8,050 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 1,600 |
| Approved in JSON | 0 |
| Pending in JSON | 1,650 |
| Audio generated | 0 |
| Terrestrial | 1150 / 7,800 |
| Aquatic | 500 / 1,900 |
| Complete matchups | 165 |
| Partial matchups | 0 |
| Untouched matchups | 805 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 55.46 words. Delivery and timing still need listening tests.

## Next generation run

The current request spans batches 012–061 (5,000 new stories). Completed 6 of 50 batches and 600 new stories. Remaining in this run: 4,400 stories. Resume at batch 018, with no audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `018.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 1-96 · Tyrannosaurus Rex vs Baryonyx
- 2-21 · Triceratops vs Gallimimus
- 3-17 · Stegosaurus vs Ceratosaurus
- 7-103 · Ankylosaurus vs Albertosaurus
- 11-95 · Velociraptor vs Megalosaurus
- 13-27 · Spinosaurus vs Protoceratops
- 16-99 · Carnotaurus vs Carcharodontosaurus
- 111-131 · Great White Shark vs Blacktip Reef Shark
- 121-153 · Greenland Shark vs Mosasaurus
- 154-159 · Tylosaurus vs Liopleurodon

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
