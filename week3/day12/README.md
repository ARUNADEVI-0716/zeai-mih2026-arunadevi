# Day 12 – Build the Second Component

## Project Title

Space Mission Knowledge Graph

## Objective

To implement a graph reasoning component that validates predicted relationships and connects spacecraft, instruments, and observable properties to generate evidence-backed answers.

## Tasks Completed

### Task 1 – Error Analysis

- Analysed Day 11 model prediction errors.
- Identified invalid relationships.
- Defined entity type validation rules.

### Task 2 – Component Implementation

- Created a typed adjacency list.
- Implemented two-hop graph reasoning.
- Included source evidence and record IDs.
- Implemented missing-edge handling.

### Task 3 – Performance Comparison

- Compared component-enabled and disabled configurations.
- Evaluated both linear and neural models.
- Recorded performance improvements and remaining errors.
- Evaluated structured two-hop development questions.

### Task 4 – Configuration Selection

- Selected the linear model based on development performance.
- Saved component settings and outputs.
- Created a reusable execution script.
- Verified output reproducibility.
- Tested complete and missing-edge scenarios.

## Results

| Metric | Linear | Neural |
|---|---:|---:|
| Accuracy before component | 88.46% | 84.62% |
| Accuracy after component | 96.15% | 92.31% |
| Complete two-hop answers | 4/4 | 3/4 |
| Supported path records | 10/11 | 8/9 |

## Selected Configuration

Linear Model + Typed Graph Reasoning

## Technologies Used

- Python
- Pandas
- Scikit-learn
- Jupyter Notebook
- Graph adjacency lists
- JSON and CSV
- SHA-256
- Git and GitHub

## Files

| File | Description |
|---|---|
| analysis.md | Detailed analysis, implementation, challenges, and learnings |
| README.md | Overview of Day 12 tasks and results |

## Limitations

The component cannot identify all semantic errors using structural validation alone. Question-level evaluation uses manually structured inputs, and the results are based only on development data.

## Status

All four task implementations completed.
