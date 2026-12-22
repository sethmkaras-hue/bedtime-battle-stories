# Battle library progress

Through batch 034. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 3,300 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 3,350 |
| Missing | 6,350 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 3,300 |
| Approved in JSON | 0 |
| Pending in JSON | 3,350 |
| Audio generated | 0 |
| Terrestrial | 2340 / 7,800 |
| Aquatic | 1010 / 1,900 |
| Complete matchups | 335 |
| Partial matchups | 0 |
| Untouched matchups | 635 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 55.18 words. Delivery and timing still need listening tests.

## Next generation run

The current request spans batches 012–061 (5,000 new stories). Completed 23 of 50 batches and 2,300 new stories. Remaining in this run: 2,700 stories. Resume at batch 035, with no audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `035.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 1-20 · Tyrannosaurus Rex vs Compsognathus
- 2-165 · Triceratops vs Troodon
- 3-72 · Stegosaurus vs Argentinosaurus
- 4-17 · Allosaurus vs Ceratosaurus
- 6-16 · Brachiosaurus vs Carnotaurus
- 7-74 · Ankylosaurus vs Dreadnoughtus
- 11-97 · Velociraptor vs Suchomimus
- 116-159 · Blue Shark vs Liopleurodon
- 117-143 · Shortfin Mako Shark vs Thresher Shark
- 118-135 · Nurse Shark vs Lemon Shark

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
