# Day 10 – Baseline Models and Experiment Design

## Project

Space Mission Knowledge Graph (P03)

## Objective

Prepare a reproducible baseline experiment for classifying relationships between spacecraft, instruments and scientific measurements.

## Work Completed

- Reviewed the previously validated feature dataset.
- Prepared training and development datasets.
- Converted predictive features into numerical representations.
- Established a majority-class reference prediction rule.
- Verified feature order and encoding consistency.
- Validated the reference rule using a synthetic example.
- Verified input checksums and sealed test protection.
- Generated the experiment specification and run log.

## Relation Classes

| Class | Description |
|---|---|
| carries | A spacecraft carries an instrument |
| measures | An instrument measures a scientific quantity |
| unrelated | No supported relationship exists between the candidate entities |

## Current Results

| Metric | Result |
|---|---|
| Source fact cards | 40 |
| Candidate entity pairs | 120 |
| Original predictive features | 7 |
| Encoded features | 61 |
| Reference prediction class | unrelated |
| Synthetic example validation | PASS |
| Final Task 1 validation checks | 7/7 PASS |
| Sealed test protection | PASS |

## Generated Artifacts

| File | Description |
|---|---|
| experiment_spec.json | Experiment configuration and reference prediction specification |
| run_log.md | Execution details and validation results |
| analysis.md | Detailed analysis, observations and key learnings |

## Key Concepts

- Baseline models
- Majority-class prediction
- Feature encoding
- Relation classification
- Data leakage prevention
- Experiment reproducibility

## Current Status

Task 1 – Completed successfully.

## Next Steps

- Train relation classification models.
- Compare trained models against the reference baseline.
- Evaluate development-set performance.
- Analyse classification errors.
- Preserve the sealed test dataset for final evaluation.
