# Day 14 - Test Failure Handling

## Project: P03 Space Mission Knowledge Graph

## Task 1 - Failure Selection and Expected Handling

- Reused the existing Day 1 Python environment.
- Successfully initialized the Day 13 inference pipeline.
- Reproduced 18 predicted edges, with 16 accepted
  and 2 rejected edges.
- Selected missing second-hop evidence as the failure mode.
- Documented expected handling before modifying code.
- Reproduced the normal ChaSTE answer with both source passages.
- Temporarily removed edge BE002 from a graph copy.
- Verified that the existing pipeline returned insufficient evidence.
- Temporarily removed source card SENT001 from an evidence index copy.
- Identified a KeyError when supporting evidence was unavailable.
- Defined safe fallback behaviour for missing source evidence.
- Preserved the original graph and evidence index.
- No existing implementation code was modified.
- Sealed test data was not evaluated.

### Observed Results

| Scenario | Observed Behaviour |
|---|---|
| Complete two-hop path | supported_candidate |
| Missing second edge | insufficient_evidence |
| Missing supporting source card | KeyError |

### Required Improvement

Add an evidence guard that prevents unsupported answers
and records the affected record ID and failure reason.

### Base Git Revision

02790a972df4b22a8783839819ae55926e4fd35d

Status: PASS

## Task 2 - Evidence Guard and Failure Logging

- Created a reusable evidence validation module.
- Checked evidence references for both graph hops.
- Validated source card availability, passage and source URL.
- Passed all five independent evidence guard unit tests.
- Integrated the evidence guard into the inference pipeline.
- Resolved the missing source card KeyError.
- Returned insufficient evidence for incomplete source evidence.
- Preserved the affected record ID and failure reason.
- Passed all three backward compatibility tests.
- Passed all three integrated evidence failure tests.
- Saved four failure records in day14_failure_log.csv.
- Verified standalone CLI execution.
- Confirmed notebook and CLI response equality.
- Verified previous component fingerprints.
- Preserved the original graph reasoning implementation.
- No model retraining was performed.
- Sealed test data was not evaluated.

### Decision Rule

Return a supported candidate only when every requested
observable has at least one complete two-hop path with
the required source evidence.

Otherwise, return insufficient evidence without
generating an unsupported answer.

### Limitation

Evidence availability checks do not establish semantic
correctness of the predicted relationships.

Status: PASS

## Task 3 - Normal, Borderline and Failure Evaluation

### Controlled Evaluation

- Evaluated nine controlled test cases.
- All nine cases passed.
- Preserved both valid controlled inputs.
- Unnecessarily deferred valid inputs: 0/2.
- Unsafe acceptances: 0.

### Boundary Evaluation

- D14_T007: Removed SENT037 from APXS evidence.
  Four candidate paths were reduced to one complete path.
  The valid answer was preserved.

- D14_T008: Removed essential source card SENT036.
  The pipeline safely returned insufficient evidence.

- D14_T009: Removed BE002 from a multi-observable query.
  The pipeline prevented a partial answer.

### Development Evaluation

- Evaluated DEV005, DEV006, DEV007 and DEV008.
- Preserved all four previous development answers.
- Complete two-hop evidence coverage: 4/4 (100%).
- Unnecessarily deferred development inputs: 0/4 (0%).

### Limitations

- Evidence completeness does not guarantee semantic correctness.
- Known semantic false positive P104 remains unresolved.
- Controlled tests are derived from development examples.
- Sealed test data was not evaluated.

Status: PASS

## Task 4 - Regression Cases and Reproducibility

### Deliverables

- Documented the final evidence acceptance decision rule.
- Created nine reusable regression cases.
- Implemented a standalone regression runner.
- Reproduced all nine regression cases successfully.
- Verified deterministic output using SHA-256.
- Reproduced the historical Day 13 failure using Git.
- Verified the current safe fallback.
- Verified sealed test integrity.
- Prepared the Day 14 handoff.

### Implementation Revision

e0d4ae51c888d052f22601bfce076543fd9cf7b4

### Regression Command

python Output/run_day14_regression.py --cases Output/regression_cases.csv --output Output/day14_regression_results.jsonl

### Regression Output SHA256

be762e5a238be4e42eca7ef6f7917e7b92783849a4607d65002709e843a8e0d3

### Final Results

| Metric | Result |
|---|---|
| Controlled evaluation | 9/9 PASS |
| Regression replay | 9/9 PASS |
| Structured development coverage | 4/4 (100%) |
| Unnecessarily deferred development inputs | 0/4 |
| Unnecessarily deferred controlled inputs | 0/2 |
| Unsafe controlled acceptances | 0 |
| Deterministic replay | PASS |
| Sealed test integrity | PASS |

### Remaining Limitations

- Semantic false positive P104 remains unresolved.
- Evidence completeness is not semantic accuracy.
- Sealed test performance has not been evaluated.

Task 4 Status: PASS

Day 14 Status: ALL FOUR TASKS COMPLETED
