# Battle library progress

Through batch 069. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 6,800 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 6,850 |
| Missing | 2,850 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 6,800 |
| Approved in JSON | 0 |
| Pending in JSON | 6,850 |
| Audio generated | 0 |
| Terrestrial | 4950 / 7,800 |
| Aquatic | 1900 / 1,900 |
| Complete matchups | 685 |
| Partial matchups | 0 |
| Untouched matchups | 285 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 54.95 words. Delivery and timing still need listening tests.

## Completed expansion and future priorities

Batches 012–061 completed the previous 5,000 stories. Batches 062–066 added 500 stories and finished aquatic coverage. Batches 067–071 cover 500 terrestrial stories. Completed 3 of 5 batches with 200 stories remaining in this expansion. Next available batch is 070. No audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `070.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 14-97 · Iguanodon vs Suchomimus
- 96-107 · Baryonyx vs Utahraptor
- 29-74 · Styracosaurus vs Dreadnoughtus
- 10-165 · Brontosaurus vs Troodon
- 24-96 · Therizinosaurus vs Baryonyx
- 29-100 · Styracosaurus vs Acrocanthosaurus
- 72-107 · Argentinosaurus vs Utahraptor
- 15-97 · Pachycephalosaurus vs Suchomimus
- 40-165 · Corythosaurus vs Troodon
- 12-99 · Deinonychus vs Carcharodontosaurus

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
