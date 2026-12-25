# Battle library progress

Through batch 082. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 8,100 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 8,150 |
| Missing | 1,550 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 8,100 |
| Approved in JSON | 0 |
| Pending in JSON | 8,150 |
| Audio generated | 0 |
| Terrestrial | 6250 / 7,800 |
| Aquatic | 1900 / 1,900 |
| Complete matchups | 815 |
| Partial matchups | 0 |
| Untouched matchups | 155 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 54.81 words. Delivery and timing still need listening tests.

## Completed expansion and future priorities

Batches 012–061 completed the previous 5,000 stories. Batches 062–066 added 500 stories and finished aquatic coverage. Batches 067–071 added 500 terrestrial stories. Batches 072–076 added 500 more. Batches 077–080 added 400 terrestrial stories. Current request covers batches 081–085. Completed 2 of 5 batches, with 300 stories remaining in this request. Next available batch is 083. No audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `083.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 10-103 · Brontosaurus vs Albertosaurus
- 14-96 · Iguanodon vs Baryonyx
- 18-24 · Dilophosaurus vs Therizinosaurus
- 21-100 · Gallimimus vs Acrocanthosaurus
- 25-107 · Oviraptor vs Utahraptor
- 27-99 · Protoceratops vs Carcharodontosaurus
- 39-97 · Edmontosaurus vs Suchomimus
- 44-99 · Maiasaura vs Carcharodontosaurus
- 72-74 · Argentinosaurus vs Dreadnoughtus
- 9-165 · Apatosaurus vs Troodon

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
