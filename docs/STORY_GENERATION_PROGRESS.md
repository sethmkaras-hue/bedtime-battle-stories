# Battle library progress

Through batch 022. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 2,100 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 2,150 |
| Missing | 7,550 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 2,100 |
| Approved in JSON | 0 |
| Pending in JSON | 2,150 |
| Audio generated | 0 |
| Terrestrial | 1500 / 7,800 |
| Aquatic | 650 / 1,900 |
| Complete matchups | 215 |
| Partial matchups | 0 |
| Untouched matchups | 755 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 55.56 words. Delivery and timing still need listening tests.

## Next generation run

The current request spans batches 012–061 (5,000 new stories). Completed 11 of 50 batches and 1,100 new stories. Remaining in this run: 3,900 stories. Resume at batch 023, with no audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `023.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 1-21 · Tyrannosaurus Rex vs Gallimimus
- 2-100 · Triceratops vs Acrocanthosaurus
- 3-10 · Stegosaurus vs Brontosaurus
- 7-102 · Ankylosaurus vs Tarbosaurus
- 11-103 · Velociraptor vs Albertosaurus
- 13-44 · Spinosaurus vs Maiasaura
- 16-39 · Carnotaurus vs Edmontosaurus
- 113-116 · Tiger Shark vs Blue Shark
- 114-143 · Great Hammerhead Shark vs Thresher Shark
- 115-154 · Bull Shark vs Tylosaurus

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
