# Day 13 – Integrate Project Inference

**Project:** P03 – Space Mission Knowledge Graph

**Week:** 3

**Date:** 09/12/2026

## Objective

Integrate the saved model and graph reasoning component into a complete inference pipeline that returns answers with supporting source evidence.

## Tasks Completed

### Task 1 – Input and Output Contract

- Defined required input and output fields.
- Implemented input validation.
- Verified stable record IDs and missing-field handling.

### Task 2 – Pipeline Integration

- Loaded the saved linear model.
- Connected model predictions with typed graph reasoning.
- Implemented two-hop inference and evidence retrieval.
- Created a standalone inference script.

### Task 3 – Execution Tracing and Validation

- Tested valid inputs, missing fields and missing graph relationships.
- Recorded 21 execution trace entries.
- Verified insufficient evidence handling.
- Confirmed that the original graph remained unchanged.

### Task 4 – Reproducibility

- Saved example inputs and expected outputs.
- Created a standalone replay script.
- Verified exact output reproduction for all three scenarios.
- Verified previous artifact and sealed test fingerprints.

## Pipeline Flow

Structured Input → Input Validation → Feature Preparation → Linear Model → Graph Reasoning → Evidence Retrieval → Structured Output

## Key Output Files

| File | Description |
|---|---|
| src/inference_contract.py | Input and output validation |
| src/run_inference.py | Integrated inference pipeline |
| Output/day13_inference_contract.json | Input and output contract |
| Output/day13_demo_output.json | Example inference response |
| Output/day13_execution_trace.csv | Execution trace records |
| Output/day13_trace_validation.csv | Scenario validation results |
| Output/examples.jsonl | Saved examples and expected outputs |
| Output/run_day13_pipeline.py | Standalone replay script |
| Output/day13_replay_results.jsonl | Replay results |
| Output/day13_reproducibility_manifest.json | Implementation and integrity fingerprints |
| Output/day13_run_log.md | Implementation and validation log |

## Results

| Metric | Result |
|---|---|
| Accepted graph relationships | 16 |
| Rejected graph relationships | 2 |
| Validation scenarios | 3/3 PASS |
| Standalone replay | 3/3 PASS |
| Two-hop evidence coverage | 4/4 (100%) |
| Previous artifact integrity | PASS |
| Sealed test integrity | PASS |

## Example Inference

Question: Which instrument on Vikram measures lunar temperature?

Graph path: Vikram → carries → ChaSTE → measures → Lunar temperature

Answer: ChaSTE

Evidence IDs: SENT005 and SENT001

If the required second relationship is missing, the pipeline returns insufficient evidence.

## Execution

The implementation is available in the project-implementation branch.

Normal inference command:

    python src/run_inference.py --input Output/day13_demo_input.json --output Output/day13_demo_output.json

Standalone replay command:

    python Output/run_day13_pipeline.py --examples Output/examples.jsonl --output Output/day13_replay_results.jsonl

## Notes

The two-hop evidence coverage is calculated using all four structured development questions. It does not represent overall model accuracy.

The sealed test data remains separate from the repository and was not used for evaluation.

## Status

All four tasks completed, validated and pushed to GitHub.

**Day 13 Status: PASS**
