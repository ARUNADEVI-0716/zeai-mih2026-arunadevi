# P03 — Day 20 Fresh Folder Replay

## Project and revision

- Project: ASTRA-KG
- Candidate: P03_D18_final_v1
- Verified revision: 0baecb189adc033cbf9602ba2706cfd60c0d64dd
- Python version: 3.11.9

## Execution command

python Output/run_day19_release.py --input Output/day19_sample_input.json --output Output/day20_fresh_observed.json

## Observed results

- Archive creation: PASS
- Fresh folder extraction: PASS
- Required files: 14/14
- D19_DEMO001: ChaSTE
- D19_DEMO002: Insufficient evidence
- Exact demonstration agreement: 2/2
- Frozen asset integrity: 24/24
- Execution time: 2.81 seconds

## Interpretation

The packaged candidate reproduced both expected
demonstration outputs from a separate extracted folder.
All frozen assets retained their expected SHA256 hashes.

No packaging errors were observed.

## Limitations

The existing Python environment was reused.
Fresh dependency installation was covered on Day 19.
UI execution and retrieval-index rebuilding were
outside this replay scope.
Source redistribution permissions remain unverified.

## Evidence

- Output/day20_package_checks.csv
- Output/day20_fresh_comparison.csv
- Output/day20_fresh_integrity.csv
- Output/day20_fresh_observed.json
- Output/day20_task3_summary.json
