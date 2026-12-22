# Battle library progress

Through batch 028. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 2,700 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 2,750 |
| Missing | 6,950 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 2,700 |
| Approved in JSON | 0 |
| Pending in JSON | 2,750 |
| Audio generated | 0 |
| Terrestrial | 1920 / 7,800 |
| Aquatic | 830 / 1,900 |
| Complete matchups | 275 |
| Partial matchups | 0 |
| Untouched matchups | 695 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 55.38 words. Delivery and timing still need listening tests.

## Next generation run

The current request spans batches 012–061 (5,000 new stories). Completed 17 of 50 batches and 1,700 new stories. Remaining in this run: 3,300 stories. Resume at batch 029, with no audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `029.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 1-58 · Tyrannosaurus Rex vs Kentrosaurus
- 2-96 · Triceratops vs Baryonyx
- 3-8 · Stegosaurus vs Parasaurolophus
- 4-13 · Allosaurus vs Spinosaurus
- 5-11 · Diplodocus vs Velociraptor
- 7-97 · Ankylosaurus vs Suchomimus
- 16-74 · Carnotaurus vs Dreadnoughtus
- 113-167 · Tiger Shark vs Sawshark
- 114-159 · Great Hammerhead Shark vs Liopleurodon
- 116-117 · Blue Shark vs Shortfin Mako Shark

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
