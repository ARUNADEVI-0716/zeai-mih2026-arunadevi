# Day 14 - Test Failure Handling

## Project Details

- Name: Arunadevi M
- Project: P03 - Space Mission Knowledge Graph
- Week: 3
- Day: 14
- Date: 10/12/2026

## Objective

Improve the reliability of the inference pipeline by identifying
failure scenarios, validating source evidence and implementing
safe response handling.

## Tasks Completed

### Task 1 - Failure Identification

- Reviewed the existing inference pipeline.
- Identified missing-edge and missing-evidence scenarios.
- Reproduced the original missing evidence failure.
- Defined expected behaviour for selected failure cases.

### Task 2 - Failure Handling Implementation

- Implemented a reusable evidence guard.
- Integrated evidence validation into the inference pipeline.
- Added insufficient evidence responses.
- Implemented structured failure logging.
- Preserved valid alternative graph paths.

### Task 3 - Failure Handling Evaluation

- Evaluated normal and borderline inputs.
- Tested missing graph relationships and incomplete evidence.
- Verified invalid input handling.
- Evaluated unnecessary deferrals.
- Passed all nine controlled evaluation cases.

### Task 4 - Regression Testing and Reproducibility

- Documented the final decision rules.
- Created nine reusable regression cases.
- Implemented a standalone regression replay script.
- Verified deterministic regression outputs.
- Verified sealed query and model partition integrity.

## Implementation Files

| File | Description |
|---|---|
| src/evidence_guard.py | Reusable evidence validation and failure logging |
| src/run_inference.py | Updated inference pipeline |
| Practice/day14_workbook.ipynb | Day 14 implementation notebook |

## Output Files

| File | Description |
|---|---|
| day14_failure_spec.json | Selected failure scenarios |
| day14_task1_summary.json | Task 1 validation summary |
| day14_failure_log.csv | Structured failure records |
| day14_task2_summary.json | Task 2 implementation summary |
| day14_controlled_evaluation.csv | Controlled evaluation results |
| day14_dev_evaluation.csv | Development evaluation results |
| day14_dev_responses.jsonl | Development inference responses |
| day14_task3_summary.json | Task 3 evaluation summary |
| day14_decision_rule.json | Final response decision rules |
| regression_cases.csv | Reusable regression cases |
| run_day14_regression.py | Regression replay script |
| day14_regression_results.jsonl | Regression replay results |
| day14_handoff.json | Implementation handoff |
| day14_run_log.md | Implementation and validation log |

## Final Results

| Validation | Result |
|---|---|
| Controlled evaluation | 9/9 PASS |
| Regression replay | 9/9 PASS |
| Development evidence coverage | 4/4 (100%) |
| Unnecessary development deferrals | 0/4 |
| Unsafe acceptances in controlled cases | 0 |
| Deterministic replay | PASS |
| Sealed test integrity | PASS |
| Sealed test evaluation | Not performed |

## Key Learnings

- Evidence validation.
- Safe failure handling.
- Structured failure logging.
- Alternative graph path handling.
- Regression testing.
- Reproducibility verification.
- Sealed test protection.

## Known Limitations

- The known P104 semantic false positive remains unresolved.
- Evidence completeness does not guarantee semantic correctness.
- Sealed test semantic review remains pending.

## Implementation Branch

The implementation code, notebook and generated outputs are
maintained in the project-implementation branch.

## Blockers

No unresolved implementation blockers.
