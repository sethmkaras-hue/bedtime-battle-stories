# Battle library progress

Through batch 029. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 2,800 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 2,850 |
| Missing | 6,850 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 2,800 |
| Approved in JSON | 0 |
| Pending in JSON | 2,850 |
| Audio generated | 0 |
| Terrestrial | 1990 / 7,800 |
| Aquatic | 860 / 1,900 |
| Complete matchups | 285 |
| Partial matchups | 0 |
| Untouched matchups | 685 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 55.35 words. Delivery and timing still need listening tests.

## Next generation run

The current request spans batches 012–061 (5,000 new stories). Completed 18 of 50 batches and 1,800 new stories. Remaining in this run: 3,200 stories. Resume at batch 030, with no audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `030.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 1-97 · Tyrannosaurus Rex vs Suchomimus
- 2-72 · Triceratops vs Argentinosaurus
- 3-95 · Stegosaurus vs Megalosaurus
- 4-107 · Allosaurus vs Utahraptor
- 5-13 · Diplodocus vs Spinosaurus
- 7-44 · Ankylosaurus vs Maiasaura
- 11-99 · Velociraptor vs Carcharodontosaurus
- 113-159 · Tiger Shark vs Liopleurodon
- 114-131 · Great Hammerhead Shark vs Blacktip Reef Shark
- 115-167 · Bull Shark vs Sawshark

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
