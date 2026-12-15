# Day 17 – Stress-test One Weakness

## Project Details

- **Project ID:** P03
- **Project Title:** Space Mission Knowledge Graph
- **Name:** Arunadevi M
- **Date:** 15/12/2026
- **Week:** 4
- **Selected Model:** Linear Baseline with Graph Reasoning
- **Evaluation Split:** Development

## Objective

Evaluate the robustness of the frozen inference pipeline by introducing a missing second-hop relationship and checking whether the system handles incomplete evidence correctly.

## Tasks Completed

### Task 1 – Select a Stress Condition

- Selected the missing second-edge stress condition.
- Loaded and verified the frozen Day 16 candidate.
- Identified six stress cases covering four development questions.
- Defined the expected behaviour for missing relationships and alternative evidence paths.

### Task 2 – Execute Paired Stress Examples

- Executed the frozen candidate on original and disturbed graph inputs.
- Removed selected second-hop relationships from temporary graph copies.
- Compared the original and modified decisions, answers and evidence paths.
- Successfully passed all six stress cases.

### Task 3 – Measure and Analyse Decision Changes

- Calculated the decision flip rate, necessary review rate and unnecessary review rate.
- Verified that the pipeline preserved supported answers when alternative evidence paths were available.
- Analysed individual stress cases and documented remaining limitations.

### Task 4 – Correction Proposal and Reproducibility

- Saved the reusable stress transformation module.
- Prepared a correction proposal with measurable success conditions.
- Verified the original graph, frozen candidate artifacts and sealed test integrity.
- Generated the required output files and completed the run log.
- Successfully executed the complete notebook in a fresh Python kernel.

## Results

| Metric | Result |
|---|---:|
| Development questions covered | 4 |
| Stress cases | 6 |
| Passed cases | 6 |
| Failed cases | 0 |
| Decision flips | 4 |
| Decision flip rate | 66.67% |
| Necessary review rate | 100% |
| Unnecessary review rate | 0% |
| Missed reviews | 0 |
| Supported answer preservation | 100% |
| Stress-test success rate | 100% |

## Generated Artifacts

| File | Description |
|---|---|
| `Output/day17_stress_spec.json` | Stress condition and experiment specification |
| `Output/stress_pairs.csv` | Original and disturbed decision comparison |
| `Output/day17_paired_responses.jsonl` | Complete paired inference responses |
| `Output/day17_stress_metrics.json` | Stress-test evaluation metrics |
| `Output/day17_stress_analysis.csv` | Individual stress-case analysis |
| `Output/day17_limitations.csv` | Remaining technical limitations |
| `Output/day17_correction_proposal.json` | Proposed corrections and success conditions |
| `Output/day17_sealed_integrity.json` | Sealed test integrity verification |
| `Output/day17_run_log.md` | Execution details and reproducibility log |
| `src/stress_transform.py` | Reusable missing-second-edge transformation |
| `Practice/day17_workbook.ipynb` | Completed practice and implementation notebook |

## Conclusion

The frozen inference pipeline successfully handled all six missing-second-edge stress cases. It returned insufficient evidence when required relationships were unavailable and preserved valid answers when alternative evidence paths existed.

No model retraining or inference logic modification was performed. The existing semantic relation error identified on Day 16 remains documented for future improvement.

## Status

- All four assigned tasks completed.
- Stress-test validation: PASS
- Frozen candidate integrity: PASS
- Sealed test integrity: PASS
- Fresh-kernel reproducibility: PASS
- Pending assigned tasks: None
