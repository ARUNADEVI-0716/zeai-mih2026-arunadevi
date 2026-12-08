# Day 12 - Build the Second Component

Project: P03 Space Mission Knowledge Graph

Date: 2026-12-08

Python: 3.11.9

Input Git revision: 85aa56340ab819319e44f2b0ff853df2be1ea875

Run command: python -m jupyterlab

Notebook: Practice/day12_workbook.ipynb

## Task 1 - Error Analysis and Decision Rules

- Reviewed 26 development predictions.
- Identified four unique error cases.
- Reviewed 35 predicted graph edge records.
- Passed all seven schema constraint tests.
- Identified two invalid edges in each model.
- Defined typed graph and two-hop decision rules.
- Preserved existing model artifacts.
- Did not evaluate sealed test data.

## Known Limitations

- P104 remains a semantic false-positive edge.
- P101 is missing from the neural graph.
- Structural validity does not guarantee factual correctness.

## Task 2 - Typed Graph Reasoning

- Implemented src/graph_reasoning.py.
- Constructed typed adjacency lists for both models.
- Retained 16 linear and 15 neural edge records.
- Verified all 31 accepted source records.
- Generated 20 two-hop evidence path records.
- Passed all 10 component tests.
- Verified missing first-edge and second-edge handling.
- Integrated source-record validation.
- Saved both source passages for each candidate path.
- Preserved the known P104 semantic error.
- Did not evaluate sealed test data.

## Task 3 - Controlled Component Comparison

- Evaluated identical 26 development relation pairs.
- Compared component enabled and disabled.
- Linear accuracy improved from 88.46% to 96.15%.
- Neural accuracy improved from 84.62% to 92.31%.
- Corrected P015 and P108 in both models.
- Reduced false-positive edges from three to one.
- Introduced no new relation classification errors.
- Evaluated DEV005 through DEV008.
- Linear component returned 4/4 complete answers.
- Neural component returned 3/4 complete answers.
- Verified 18/18 question-specific evidence paths.
- Overall path support was 10/11 for linear.
- Overall path support was 8/9 for neural.
- Documented remaining errors P104 and P101.
- Used manual structured query mappings.
- Used gold labels only for evaluation.
- Did not evaluate sealed test data.

### Metric Denominators

- Relation accuracy: all 26 development pairs.
- Complete answer coverage: all four two-hop questions.
- Path support: all returned evidence path records.

### Evaluation Limitation

The disabled configuration does not perform joins.
Its zero complete-chain rate does not imply that
relevant individual evidence edges are unavailable.

Question mappings include preselected observable
targets, so this is a controlled reasoning evaluation,
not an end-to-end natural language QA benchmark.


## Task 4 - Configuration and Reproducibility

- Selected the linear baseline with typed graph reasoning.
- Selection was based exclusively on development evidence.
- Saved component settings and input fingerprints.
- Preserved enabled and disabled relation outputs.
- Preserved enabled and disabled question outputs.
- Created an independent execution script.
- Rebuilt all 20 evidence path records.
- Selected 11 linear evidence path records.
- Verified byte-for-byte component reproducibility.
- Saved an identical submission copy of the component code.
- Demonstrated a complete two-hop answer.
- Demonstrated insufficient evidence when the second edge is missing.
- Preserved the known semantic error P104.
- Did not evaluate sealed test data.

### Reproduction Command

    python src/run_graph_reasoning.py

### Code and Output Fingerprints

- Input Git revision: de867196778f9dee48d0147e6df3d80d334d2daf
- Component SHA256: b1e926719844fe795d64b51af662670967cab86b78ad4d26a1652166ca7a5dcd
- Runner SHA256: 84116e44a4c7c3328945bc0f9fcd9b4294d78e726f2a52416e458c8e47a54a7d
- Original output SHA256: db1843f27634a02d831eb9dcb1eb08cec4d08d634242751d44e2150517d717d0
- Rebuilt output SHA256: db1843f27634a02d831eb9dcb1eb08cec4d08d634242751d44e2150517d717d0

### Final Development Results

- Relation accuracy: 25/26 (96.15%).
- Macro F1: 96.66%.
- Complete two-hop answer coverage: 4/4 (100%).
- Supported evidence path records: 10/11 (90.91%).

### Remaining Limitations

- P104 remains a semantic false positive.
- Source-record matching does not prove semantic correctness.
- Question evaluation uses manually specified entity and observable targets.
- The development set contains only four two-hop questions.
- No sealed test performance is claimed.

## Status

Task 1: PASS

Task 2: PASS

Task 3: PASS

Task 4: PASS


## Day 12 Final Status

- Task 1: PASS
- Task 2: PASS
- Task 3: PASS
- Task 4: PASS
- Overall implementation: PASS
- Blockers: None
