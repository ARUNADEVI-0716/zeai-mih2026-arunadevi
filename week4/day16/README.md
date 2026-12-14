## Week 4 - Day 16: Benchmark and Diagnose

### Objective

To evaluate the frozen Day 15 candidate against the original Day 10 baseline using the same development cohort, analyse performance improvements, identify remaining failures, and prepare for Day 17.

### Analysis Completed

- Reviewed and locked the original evaluation metrics and denominators.
- Verified the consistency of all 26 development records.
- Compared the linear baseline, neural model, and frozen candidate.
- Analysed relation classification and graph triple performance.
- Evaluated supported two-hop answers.
- Performed group-wise evaluation and paired prediction analysis.
- Identified and investigated the highest-priority remaining failure.
- Verified reproducibility and sealed test protection.

### Benchmark Results

| Metric | Linear Baseline | Neural Model | Frozen Candidate |
|---|---:|---:|---:|
| Correct predictions | 23/26 | 22/26 | 25/26 |
| Accuracy | 88.46% | 84.62% | 96.15% |
| Macro F1 | 0.899749 | 0.844444 | 0.966583 |
| Triple F1 | 0.880000 | 0.833333 | 0.956522 |
| Complete two-hop answers | 0/4 | 0/4 | 4/4 |

The baseline and neural two-hop results represent the component-off configuration without graph joining.

### Group-wise Analysis

| Relation | Records | Baseline Accuracy | Candidate Accuracy |
|---|---:|---:|---:|
| carries | 6 | 100% | 100% |
| measures | 9 | 100% | 100% |
| unrelated | 11 | 72.73% | 90.91% |

The frozen candidate improved overall accuracy by 7.69 percentage points.

Two incorrect predictions, P015 and P108, were corrected without introducing new errors.

### Key Observations

- The frozen candidate performed better than both the original linear baseline and neural model.
- Typed graph validation helped remove structurally invalid relationships.
- The unrelated relation class showed the highest improvement.
- All four structured development questions produced complete supported two-hop answers.
- High model confidence does not always guarantee semantic correctness.
- Structural validation alone cannot eliminate every incorrect relationship.

### Failure Analysis

| Parameter | Observation |
|---|---|
| Failure ID | P104 |
| Edge ID | BE014 |
| Source sentence | SENT036 |
| Expected relation | unrelated |
| Predicted relation | measures |
| Linear confidence | 90.67% |
| Neural confidence | 99.37% |
| Priority | High |

Both models incorrectly associated ChaSTE with seismicity.

The original source passage describes ChaSTE as measuring thermal conductivity and temperature, while ILSA measures seismicity.

The incorrect relationship passed structural validation because the entity types were valid. However, the relationship was not semantically supported by the source passage.

The failure was identified as a cross-clause semantic relation error.

Individual feature contributions were not experimentally isolated.

### Technical Learnings

- Importance of using the same evaluation cohort when comparing model versions.
- Difference between pooled accuracy and unweighted group accuracy.
- Identifying improvements and regressions through paired prediction analysis.
- Understanding the difference between structural and semantic evidence validation.
- Tracing incorrect predictions to input features, source passages, and decision logic.
- Defining the correct numerator and denominator for supported two-hop answers.
- Maintaining reproducibility and protecting sealed test data.

### Limitations

- Small development cohort of 26 relation records.
- Only four structured two-hop development questions.
- Entity and observable IDs are provided in advance.
- Historical retrieval metrics were verified without fresh retrieval execution.
- One semantic relation error remains unresolved.
- Sealed test performance remains unevaluated.

### Validation Summary

| Task | Validation | Status |
|---|---:|---|
| Task 1 - Lock evaluation cohort | 13/13 | PASS |
| Task 2 - Paired benchmark evaluation | 11/11 | PASS |
| Task 3 - Group-wise failure diagnosis | 12/12 | PASS |
| Task 4 - Final benchmark and handoff | 17/17 | PASS |
| Total | 53/53 | PASS |

The complete notebook was executed again using a fresh Jupyter kernel, and all 53 validation checks passed.

All three demonstration cases reproduced the expected frozen responses.

Both sealed file checksums remained unchanged.

### Next Steps

Investigate relation-aware, clause-level semantic evidence validation to resolve P104.

The proposed improvement should preserve valid relationships, maintain supported two-hop answers, and avoid introducing new prediction errors.

The frozen Day 16 benchmark will be used as the comparison reference for Day 17.

### Status

- All four assigned tasks completed.
- All 53 validation checks passed.
- Fresh-kernel reproducibility verified.
- Sealed test protection verified.
- No model retraining performed.
- No decision logic modification performed.
- Day 17 handoff prepared.

**Day 16 Status: COMPLETED**
