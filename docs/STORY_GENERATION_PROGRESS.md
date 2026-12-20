# Battle library progress

Through batch 018. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 1,700 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 1,750 |
| Missing | 7,950 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 1,700 |
| Approved in JSON | 0 |
| Pending in JSON | 1,750 |
| Audio generated | 0 |
| Terrestrial | 1220 / 7,800 |
| Aquatic | 530 / 1,900 |
| Complete matchups | 175 |
| Partial matchups | 0 |
| Untouched matchups | 795 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each completed batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 55.57 words. Delivery and timing still need listening tests.

## Next generation run

The current request spans batches 012–061 (5,000 new stories). Completed 7 of 50 batches and 700 new stories. Remaining in this run: 4,300 stories. Resume at batch 019, with no audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Write `019.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 1-18 · Tyrannosaurus Rex vs Dilophosaurus
- 2-58 · Triceratops vs Kentrosaurus
- 3-25 · Stegosaurus vs Oviraptor
- 7-8 · Ankylosaurus vs Parasaurolophus
- 11-14 · Velociraptor vs Iguanodon
- 13-95 · Spinosaurus vs Megalosaurus
- 16-27 · Carnotaurus vs Protoceratops
- 111-167 · Great White Shark vs Sawshark
- 131-153 · Blacktip Reef Shark vs Mosasaurus
- 115-159 · Bull Shark vs Liopleurodon

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
