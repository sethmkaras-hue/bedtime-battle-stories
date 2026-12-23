# Battle library progress

Through batch 061. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 6,000 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 6,050 |
| Missing | 3,650 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 6,000 |
| Approved in JSON | 0 |
| Pending in JSON | 6,050 |
| Audio generated | 0 |
| Terrestrial | 4230 / 7,800 |
| Aquatic | 1820 / 1,900 |
| Complete matchups | 605 |
| Partial matchups | 0 |
| Untouched matchups | 365 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 55.01 words. Delivery and timing still need listening tests.

## Completed expansion and future priorities

Batches 012–061 complete the requested expansion. All 50 batches and 5,000 new stories are written. No stories remain in this request. If another expansion is requested, start with batch 062.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `062.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 4-165 · Allosaurus vs Troodon
- 5-98 · Diplodocus vs Giganotosaurus
- 6-99 · Brachiosaurus vs Carcharodontosaurus
- 8-100 · Parasaurolophus vs Acrocanthosaurus
- 9-97 · Apatosaurus vs Suchomimus
- 10-95 · Brontosaurus vs Megalosaurus
- 12-107 · Deinonychus vs Utahraptor
- 143-159 · Thresher Shark vs Liopleurodon
- 155-166 · Plesiosaurus vs Megalodon
- 158-167 · Kronosaurus vs Sawshark

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
