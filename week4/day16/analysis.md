# Day 16 - Benchmark and Diagnose

## Objective

The objective of today's tasks was to evaluate the frozen Day 15 candidate against the original Day 10 baseline using the same development cohort, compare their performance, identify remaining failures, and prepare the required evidence for Day 17.

## Task 1 - Lock Metrics and Comparison Cohort

I reviewed the Day 10 experiment specification, evaluation metrics, dataset splits, and Day 15 checkpoint.

I locked the evaluation cohort to the same 26 development records belonging to family F01. I verified that the baseline, neural model, and frozen candidate used the same record IDs and gold relation labels.

The evaluation metrics included:

- Relation classification accuracy
- Macro F1-score
- Triple precision, recall, and F1-score
- Fraction of answers with two supported hops
- Historical retrieval Hit@3

The two-hop evaluation cohort contained four structured development questions.

I also verified that there was no overlap between the development, training, and sealed test partitions.

All 13 validation checks passed.

## Task 2 - Paired Benchmark Evaluation

I evaluated the original Day 10 linear baseline, Day 11 neural model, and frozen Day 15 candidate using the same development cohort.

Before evaluation, I verified the locked input fingerprints and frozen checkpoint artifacts.

The original baseline predictions and evaluation metrics were successfully reproduced.

### Benchmark Results

| Metric | Day 10 Linear | Day 11 Neural | Frozen Candidate |
|---|---:|---:|---:|
| Development records | 26 | 26 | 26 |
| Correct predictions | 23 | 22 | 25 |
| Relation accuracy | 88.46% | 84.62% | 96.15% |
| Macro F1 | 0.899749 | 0.844444 | 0.966583 |
| Complete triple matches | 11/11 | 10/11 | 11/11 |
| Triple F1 | 0.880000 | 0.833333 | 0.956522 |
| Complete two-hop answers | 0/4 | 0/4 | 4/4 |

The baseline and neural two-hop results represent the component-off configuration, where graph joining was not enabled.

The frozen candidate achieved an accuracy improvement of 7.69 percentage points compared with the original linear baseline.

Two incorrect predictions were corrected without introducing any new errors.

### Retrieval Reference

| Method | Hit@3 | Answerable Queries |
|---|---:|---:|
| Lexical retrieval | 62.50% | 5/8 |
| Dense retrieval | 100.00% | 8/8 |

These retrieval metrics were recomputed from previously saved evaluation results. Fresh retrieval execution was not performed.

All 11 validation checks passed.

## Task 3 - Group-wise Evaluation and Failure Diagnosis

I grouped the development records based on their actual relation classes and compared the performance of all three versions.

### Group-wise Results

| Relation | Records | Linear Correct | Neural Correct | Candidate Correct |
|---|---:|---:|---:|---:|
| carries | 6 | 6 | 5 | 6 |
| measures | 9 | 9 | 9 | 9 |
| unrelated | 11 | 8 | 8 | 10 |
| Total | 26 | 23 | 22 | 25 |

The candidate correctly classified all carries and measures records.

The unrelated class accuracy improved from 72.73% to 90.91%.

I verified that the pooled group accuracy matched the overall benchmark accuracy.

### Prediction Disagreements

| Record ID | Observation |
|---|---|
| P015 | Invalid relationship corrected by graph validation |
| P101 | Linear and candidate predictions correct; neural prediction incorrect |
| P104 | Incorrect prediction retained by both models and the candidate |
| P108 | Invalid relationship corrected by graph validation |

### Highest-Priority Failure

- Pair ID: P104
- Edge ID: BE014
- Sentence ID: SENT036
- Expected relation: unrelated
- Predicted relation: measures
- Linear confidence: 90.67%
- Neural confidence: 99.37%

Both models incorrectly predicted that ChaSTE measures seismicity.

The original source passage describes ChaSTE and ILSA in separate clauses. ChaSTE measures thermal conductivity and temperature, while ILSA measures seismicity.

The incorrect relationship passed entity type validation and source-record validation because an Instrument-to-Observable relationship is structurally valid.

However, the source passage does not semantically support the predicted relationship.

The primary failure was identified as a semantic relation classification error, with a contributing limitation in graph decision logic.

Individual feature contributions were not experimentally isolated.

I also observed that P101 is a valid carries relationship that crosses a semicolon. Therefore, rejecting every cross-clause relationship would not be a suitable solution.

All 12 validation checks passed.

## Task 4 - Final Benchmark and Day 17 Handoff

I verified the final benchmark, saved the group counts, and documented the highest-priority failure.

### Practice Exercise

Original input:

[(9, 10), (2, 5)]

Expected result: 11/15 = 0.733333

Observed result: 0.733333

Project-specific input:

[(6, 6), (9, 9), (10, 11)]

Expected result: 25/26 = 0.961538

Observed result: 0.961538

I understood that the overall accuracy should be calculated using the total number of correct predictions divided by the total number of records, rather than taking an unweighted average of group accuracies.

### Two-Hop Evaluation

The numerator represents questions with complete answers supported by both required graph relationships and their source evidence.

The denominator includes all four locked structured development questions, including any incomplete or unanswered cases.

- Supported answers: 4
- Total questions: 4
- Supported two-hop answer fraction: 100%

This result applies only to the structured development cohort and does not represent overall natural-language question-answering accuracy.

### Demonstration Results

| Record ID | Scenario | Observed Status | Validation |
|---|---|---|---|
| TRACE001 | Normal two-hop answer | supported_candidate | PASS |
| D14_T007 | Alternative valid path | supported_candidate | PASS |
| D14_T002 | Missing second edge | insufficient_evidence | PASS |

All three demonstration cases were executed in a fresh Python process.

The responses matched the frozen Day 15 outputs, and the original graph was preserved.

### Execution Command

python Output/run_day15_replay.py --inputs Output/day15_replay_inputs.jsonl --output Output/day16_demo_outputs.jsonl

### Observed Result and Interpretation

For the question "Which instrument on Vikram measures lunar temperature?", the pipeline returned ChaSTE with source evidence SENT005 and SENT001.

When the required second edge was removed, the pipeline returned insufficient evidence instead of generating an unsupported answer.

This confirmed that the existing evidence guard continued to work correctly.

### Sealed Test Protection

Both sealed file checksums matched the original Day 9 manifest.

- Sealed query integrity: PASS
- Sealed model integrity: PASS
- Development and sealed overlap: 0
- Frozen input integrity: 11/11 PASS
- Sealed test evaluation: Not performed

No sealed records were parsed, and no sealed predictions were generated.

### Reproducibility

The complete Day 16 notebook was executed again using a fresh Jupyter kernel.

All four tasks completed successfully, and all 53 validation checks passed again.

All 17 Task 4 validation checks passed.

## Key Learnings

- Understood the importance of evaluating different model versions using the same cohort and metric definitions.
- Learned how to calculate pooled metrics from groups of different sizes.
- Understood how paired evaluation helps identify improved and regressed predictions.
- Learned that high model confidence does not always indicate factual correctness.
- Understood the difference between structural graph validation and semantic evidence validation.
- Learned how to trace an incorrect prediction to its input features, source passage, and decision logic.
- Understood the importance of preserving frozen checkpoints and protecting sealed test data.

## Limitations

- The development cohort contains only 26 relation records.
- Two-hop evaluation contains only four structured questions.
- Entity and observable IDs are provided in advance.
- Retrieval performance was not freshly evaluated.
- Source traceability does not guarantee semantic correctness.
- One semantic relation error remains unresolved.
- Sealed test performance remains unevaluated.

## Next Steps

Day 17 should investigate relation-aware, clause-level semantic evidence validation to address P104.

The improvement should preserve valid relationships such as P101 and P102, avoid introducing new errors, and maintain the existing supported two-hop answers.

The Day 16 benchmark will be used as the comparison reference.

## Final Status

- Task 1: PASS (13/13)
- Task 2: PASS (11/11)
- Task 3: PASS (12/12)
- Task 4: PASS (17/17)
- Total validation checks: 53/53 PASS
- Fresh notebook execution: PASS
- Model retraining: Not performed
- Decision logic modification: Not performed
- Sealed test evaluation: Not performed
- Day 17 handoff: READY

All four assigned tasks were completed successfully.
