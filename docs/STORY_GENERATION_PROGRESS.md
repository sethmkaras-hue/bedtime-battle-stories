# Battle library progress

Through batch 031. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 3,000 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 3,050 |
| Missing | 6,650 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 3,000 |
| Approved in JSON | 0 |
| Pending in JSON | 3,050 |
| Audio generated | 0 |
| Terrestrial | 2130 / 7,800 |
| Aquatic | 920 / 1,900 |
| Complete matchups | 305 |
| Partial matchups | 0 |
| Untouched matchups | 665 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 55.29 words. Delivery and timing still need listening tests.

## Next generation run

The current request spans batches 012–061 (5,000 new stories). Completed 20 of 50 batches and 2,000 new stories. Remaining in this run: 3,000 stories. Resume at batch 032, with no audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `032.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 1-95 · Tyrannosaurus Rex vs Megalosaurus
- 2-99 · Triceratops vs Carcharodontosaurus
- 3-96 · Stegosaurus vs Baryonyx
- 4-16 · Allosaurus vs Carnotaurus
- 5-107 · Diplodocus vs Utahraptor
- 6-13 · Brachiosaurus vs Spinosaurus
- 8-11 · Parasaurolophus vs Velociraptor
- 113-121 · Tiger Shark vs Greenland Shark
- 116-143 · Blue Shark vs Thresher Shark
- 117-155 · Shortfin Mako Shark vs Plesiosaurus

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
