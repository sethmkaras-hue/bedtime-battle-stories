# Battle library progress

Through batch 018 plus 30 stories in batch 019. The user approved the original 50 as the writing benchmark. Their JSON review fields remain unchanged. All 1,730 additional stories await parent review. No narration generated.

| Measure | Count |
|---|---:|
| Required | 9,700 |
| Written and structurally valid | 1,780 |
| Missing | 7,920 |
| Invalid | 0 |
| Approved by user | 50 |
| Pending parent review | 1,730 |
| Approved in JSON | 0 |
| Pending in JSON | 1,780 |
| Audio generated | 0 |
| Terrestrial | 1250 / 7,800 |
| Aquatic | 530 / 1,900 |
| Complete matchups | 178 |
| Partial matchups | 0 |
| Untouched matchups | 792 |

The required IDs in `manifest.json` stay fixed. The companion `coverage.json` maps each batch to its occupied IDs. Repository counts exclude any separate deployment edits. Compare exports before writing. The validator found no duplicates or similarity warnings. Mean length is 55.59 words. Delivery and timing still need listening tests.

## Next generation run

The current request spans batches 012–061 (5,000 new stories). Completed 7 of 50 batches plus 30 stories in batch 019 for 730 new stories total. Remaining in this run: 4,270 stories. Resume at terrestrial-7-8-w7-v1 in batch 019 on stories/next-5000 (draft PR #17), with no audio or automatic approvals.

Read AGENTS.md and docs/STORY_WRITING_GUIDE.md. Compare the required manifest with coverage and the actual batch files. Run `.venv/bin/python -m scripts.battles missing`. Preserve the first 30 entries and append the remaining 70 to `019.json` with all five variations per winner for each pair below, skipping occupied slots. Keep batch 001 unchanged, use pending review, and generate no audio.

- 7-8 · Ankylosaurus vs Parasaurolophus
- 11-14 · Velociraptor vs Iguanodon
- 13-95 · Spinosaurus vs Megalosaurus
- 16-27 · Carnotaurus vs Protoceratops
- 111-167 · Great White Shark vs Sawshark
- 131-153 · Blacktip Reef Shark vs Mosasaurus
- 115-159 · Bull Shark vs Liopleurodon

Run `.venv/bin/python -m scripts.battles validate` against all batches. Review anatomy, cause and effect, spoken rhythm and repeated sequences. Refresh coverage and this tracker before committing each batch.
