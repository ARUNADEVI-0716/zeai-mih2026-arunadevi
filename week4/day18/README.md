# Day 18 – Select and Evaluate the Final Model

## Project Details

- **Project ID:** P03
- **Project Title:** Space Mission Knowledge Graph
- **Name:** Arunadevi M
- **Date:** 16/12/2026
- **Week:** 4
- **Selected Model:** Linear Baseline with Graph Reasoning and Semantic Validation
- **Evaluation Split:** Development and Sealed

## Objective

Improve the existing inference pipeline based on the Day 17 findings, compare the original and improved settings using development data, freeze the final candidate and evaluate its performance on the sealed test partition.

## Tasks Completed

### Task 1 – Select an Improvement

- Reviewed the Day 17 correction proposal and remaining semantic relation error.
- Selected clause-level semantic validation for the `measures` relationship.
- Identified the expected benefits and limitations of the proposed improvement.
- Defined measurable acceptance criteria using development data only.

### Task 2 – Compare and Freeze the Final Candidate

- Implemented a reusable semantic validation module.
- Compared the original and improved pipelines using 26 development relation pairs.
- Corrected the remaining P104 semantic relation error.
- Improved development relation accuracy from 96.15% to 100%.
- Preserved all four complete two-hop development answers.
- Successfully passed all six stress regression cases.
- Selected and froze the improved linear model pipeline.
- Recorded the frozen Git revision and 24 asset fingerprints.

### Task 3 – Evaluate the Final Candidate

- Verified the frozen candidate and original sealed partition integrity.
- Evaluated the frozen candidate on 21 sealed relation pairs.
- Successfully predicted all 21 relation pairs without retraining the model.
- Generated classification metrics and the confusion matrix.
- Reproduced all eight reference development retrieval rankings.
- Evaluated the existing dense retrieval method separately using sealed queries.
- Achieved 100% Hit@3 for all eight answerable sealed questions.
- Preserved the frozen candidate without post-evaluation tuning.

### Task 4 – Final Packaging and Verification

- Generated the final evaluation summary and aggregate performance metrics.
- Documented the selected model, frozen revision, evaluation splits and remaining limitations.
- Verified all 24 frozen candidate asset fingerprints.
- Verified the sealed model partition, sealed queries and retrieval index integrity.
- Successfully verified all 12 final deliverables.
- Excluded individual sealed predictions and ground-truth labels from Git tracking.

## Results

| **Metric** | **Result** |
|---|---:|
| Original development relation accuracy | 96.15% |
| Improved development relation accuracy | 100% |
| Correct development predictions | 26/26 |
| New development relation errors | 0 |
| Development macro F1 | 1.000000 |
| Development two-hop answers | 4/4 |
| Stress regression cases passed | 6/6 |
| Sealed relation pairs | 21 |
| Correct sealed predictions | 21 |
| Incorrect sealed predictions | 0 |
| Sealed relation accuracy | 100% |
| Sealed macro F1 | 0.666667 |
| Sealed weighted F1 | 1.000000 |
| Sealed accepted edges | 12 |
| Sealed rejected edges | 0 |
| Development retrieval ranking replay | 8/8 |
| Sealed answerable queries evaluated | 8 |
| Sealed retrieval Hit@1 | 75% |
| Sealed retrieval Hit@3 | 100% |
| Sealed retrieval MRR@3 | 0.854167 |
| Training and development pair-ID overlap | 0 |
| Post-evaluation tuning | None |

## Generated Artifacts

| **File** | **Description** |
|---|---|
| `Output/day18_improvement_spec.json` | Selected improvement and acceptance criteria |
| `Output/day18_task1_summary.json` | Improvement selection summary |
| `Output/day18_relation_comparison.csv` | Original and improved relation comparison |
| `Output/day18_development_metrics.csv` | Development evaluation metrics |
| `Output/day18_semantic_audit.csv` | Semantic validation audit results |
| `Output/day18_two_hop_results.csv` | Development two-hop evaluation results |
| `Output/day18_stress_regression.csv` | Stress regression results |
| `Output/day18_final_accepted_edges.csv` | Final accepted development relationships |
| `Output/day18_final_rejected_edges.csv` | Final rejected development relationships |
| `Output/day18_final_candidate.json` | Frozen final candidate configuration |
| `Output/day18_final_metrics.csv` | Final relation evaluation metrics |
| `Output/day18_final_retrieval_metrics.csv` | Development and sealed retrieval metrics |
| `Output/day18_sealed_class_report.csv` | Aggregate sealed classification report |
| `Output/day18_sealed_confusion_matrix.csv` | Sealed evaluation confusion matrix |
| `Output/day18_sealed_execution.json` | Sealed relation evaluation execution record |
| `Output/day18_sealed_retrieval_execution.json` | Sealed retrieval evaluation execution record |
| `Output/day18_final_summary.json` | Final evaluation summary and limitations |
| `src/semantic_guard.py` | Reusable clause-level semantic validation |
| `src/final_pipeline.py` | Improved inference pipeline |
| `src/final_evaluation.py` | Reusable partition evaluation module |
| `Practice/day18_workbook.ipynb` | Completed practice and implementation notebook |

## Conclusion

The improved inference pipeline successfully corrected the remaining semantic relation error and achieved 100% relation accuracy on both the development and sealed partitions.

The existing graph reasoning and missing-edge handling capabilities were preserved, with all four development two-hop questions and six stress regression cases passing.

The existing dense retrieval method achieved 100% Hit@3 for answerable sealed queries.

The lower sealed macro F1 score was caused by the absence of `carries` examples in the sealed partition. Complete sealed two-hop answering and unsupported-question rejection remain unevaluated.

No model retraining or post-evaluation tuning was performed. The frozen candidate, sealed data and retrieval assets remained unchanged after evaluation.

## Status

- All four technical tasks completed.
- Development evaluation: PASS
- Stress regression validation: PASS
- Sealed relation evaluation: COMPLETED
- Sealed retrieval evaluation: COMPLETED
- Frozen candidate integrity: PASS
- Sealed test integrity: PASS
- Retrieval index integrity: PASS
- Final deliverable verification: PASS
- Pending documentation: Day 18 run log.
