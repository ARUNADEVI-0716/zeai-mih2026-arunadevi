# Day 17 - Stress-test One Weakness

## Project and Environment

- Project: P03 Space Mission Knowledge Graph
- Day: 17
- Base revision: c8a3218809e1e7c90c323900bfcd54308cfce61d
- Frozen candidate: 754ebb01af6d2bd4c5fe229077d39330df71ff84
- Python: 3.11.9
- Model: linear_baseline
- Evaluation split: Development

## Input Paths

- Output/day16_handoff.json
- Output/day16_two_hop_cohort.csv
- Output/baseline_edges.csv
- Output/model/
- Output/sealed_manifest.json

## Command and Settings

Replay command:
python -m jupyter nbconvert --to notebook --execute Practice/day17_workbook.ipynb --output day17_replay.ipynb --output-dir Practice

Stress condition: Missing second edge.
Transformation: Remove selected measures edges
from a temporary copy of the accepted graph.

## Expected and Observed Outputs

- Stress cases: 6
- Passed: 6
- Failed: 0
- Decision flips: 4
- Decision flip rate: 66.67% (4/6)
- Necessary review rate: 100% (4/4)
- Unnecessary review rate: 0% (0/2)
- Supported answer preservation: 100% (2/2)

## Sample Result

Stress ID: D17_S001
Query ID: DEV005
Removed edge: BE002

Original: supported_candidate
Disturbed: insufficient_evidence

Interpretation:
The candidate correctly refuses an incomplete
answer when required second-hop evidence is missing.

## Two-Hop Evaluation Denominator

Four registered structured development questions.
The original candidate answers all four with
both required hops supported.

The six stress pairs form a separate evaluation
cohort and must not replace the original denominator.

## Limitations

- Evaluation covers six controlled stress cases.
- P104 semantic relation error remains unresolved.
- Results do not establish generalisation to unseen families.

## Artifacts and Handoff

- Output/stress_pairs.csv
- Output/day17_paired_responses.jsonl
- Output/day17_stress_metrics.json
- Output/day17_stress_analysis.csv
- Output/day17_limitations.csv
- Output/day17_correction_proposal.json
- Output/day17_sealed_integrity.json
- src/stress_transform.py
- Practice/day17_workbook.ipynb

## Integrity

- Original graph preservation: PASS
- Day 16 artifact integrity: PASS
- Sealed test integrity: PASS
- Model retrained: No
- Decision logic modified: No

Correction proposal prepared for subsequent evaluation.
