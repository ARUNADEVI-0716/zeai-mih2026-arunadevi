# Day 15 – Checkpoint the Working Pipeline

## Project Details

- Project ID: P03
- Project Title: Space Mission Knowledge Graph
- Week: 3
- Day: 15
- Date: 11/12/2026
- Implementation Branch: `project-implementation`
- Selected Model: Linear Baseline
- Python Version: 3.11.9

## Objective

Verify the reproducibility of the integrated inference pipeline using saved artifacts and prepare the Week 3 checkpoint for Day 16.

## Tasks Completed

### Task 1 – Fitted Asset Inventory

- Reviewed the existing model and supporting artifacts.
- Identified 21 fitted and supporting assets.
- Recorded artifact paths, sizes and SHA-256 fingerprints.
- Selected three representative replay inputs.

### Task 2 – Fresh Process Execution

- Created a reusable replay script.
- Reloaded the saved linear baseline model.
- Executed the integrated inference pipeline in a fresh Python process.
- Recorded runtime versions, execution commands and observed responses.
- Verified that the original graph and fitted assets remained unchanged.

### Task 3 – Replay Output Comparison

- Compared all three replay outputs against their expected results.
- Verified both source passages for supported responses.
- Tested alternative path recovery and missing-edge handling.
- Repeated the execution to verify deterministic behaviour.
- Recorded comparison results, metrics and source traceability.

### Task 4 – Week 3 Checkpoint

- Recorded the exact implementation revision.
- Created the checkpoint artifact inventory.
- Verified sealed test integrity.
- Documented remaining limitations.
- Generated the Week 3 manifest and Day 16 handoff.

## Replay Results

| Record ID | Scenario | Observed Answer | Status |
|---|---|---|---|
| TRACE001 | Normal two-hop reasoning | ChaSTE | supported_candidate |
| D14_T007 | Alternative valid path | Elemental composition | supported_candidate |
| D14_T002 | Missing second edge | Insufficient evidence | insufficient_evidence |

## Pipeline Demonstration

### Normal Two-Hop Path

Vikram → ChaSTE → Lunar temperature

- First edge: BE008
- Second edge: BE002
- Evidence: SENT005 and SENT001
- Path confidence: 0.7091

### Alternative Valid Path

Pragyan → APXS → Elemental composition

- First edge: BE010
- Second edge: BE006
- Evidence: SENT006 and SENT004
- Path confidence: 0.8612

### Missing Second Edge

The required edge BE002 was removed temporarily during replay.

The pipeline returned insufficient evidence without producing a partial answer or unsupported source evidence.

## Validation Results

| Validation | Result |
|---|---|
| Fitted and supporting asset integrity | 21/21 PASS |
| Replay validation | 3/3 PASS |
| Historical exact output comparison | 1/1 PASS |
| Regression contract comparison | 2/2 PASS |
| Source evidence traceability | 4/4 PASS |
| Missing second edge handling | PASS |
| Alternative path recovery | PASS |
| Deterministic replay | PASS |
| SHA-256 comparison | PASS |
| Sealed query integrity | PASS |
| Sealed model integrity | PASS |
| Unsafe acceptances | 0 |
| Unnecessary deferrals | 0 |

## Replay Metrics

- Replay validation rate: 100% (3/3).
- Overall complete two-hop coverage: 66.67% (2/3).
- Expected-supported coverage: 100% (2/2).

The overall replay denominator includes one intentionally unsupported missing-edge case. These metrics describe controlled replay results rather than unseen test performance.

## Runtime Environment

| Component | Version |
|---|---|
| Python | 3.11.9 |
| NumPy | 2.4.6 |
| Pandas | 3.1.1 |
| Scikit-learn | 1.9.1 |
| Joblib | 1.6.0 |
| SciPy | 1.17.1 |

## Execution Command

Run the following command from the project root using the existing virtual environment:

`python Output/run_day15_replay.py --inputs Output/day15_replay_inputs.jsonl --output Output/day15_replay_outputs.jsonl`

## Generated Artifacts

| File | Description |
|---|---|
| `Output/day15_asset_inventory.csv` | Fitted and supporting asset inventory |
| `Output/day15_replay_inputs.jsonl` | Selected replay records |
| `Output/run_day15_replay.py` | Reusable replay script |
| `Output/day15_replay_outputs.jsonl` | Fresh-process responses |
| `Output/day15_runtime_versions.json` | Runtime environment details |
| `Output/day15_asset_integrity.csv` | Asset fingerprint verification |
| `Output/day15_replay_comparison.csv` | Expected and observed comparison |
| `Output/day15_replay_metrics.json` | Replay evaluation metrics |
| `Output/day15_difference_analysis.csv` | Controlled difference analysis |
| `Output/day15_source_traceability.csv` | Source evidence verification |
| `Output/day15_repeat_replay_outputs.jsonl` | Repeated execution results |
| `Output/day15_reproducibility.json` | Deterministic replay verification |
| `Output/day15_checkpoint_inventory.csv` | Frozen checkpoint artifact inventory |
| `Output/day15_sealed_integrity.json` | Sealed test fingerprint verification |
| `Output/day15_open_limitations.csv` | Remaining limitations |
| `Output/week3_manifest.md` | Week 3 checkpoint manifest |
| `Output/day15_handoff.json` | Day 16 handoff |
| `Output/day15_run_log.md` | Frozen implementation execution log |
| `Output/day15_final_run_log.md` | Completed Day 15 execution log |
| `Output/day15_task1_summary.json` | Task 1 summary |
| `Output/day15_task2_summary.json` | Task 2 summary |
| `Output/day15_task3_summary.json` | Task 3 summary |
| `Output/day15_task4_summary.json` | Task 4 summary |
| `Practice/day15_workbook.ipynb` | Executed practice workbook |

## Sealed Test Protection

The sealed query file and sealed model partition were verified using their original SHA-256 fingerprints.

No sealed test evaluation, prediction generation or model tuning was performed.

## Day 16 Handoff

The frozen implementation revision, replay commands, representative records, observed results, metrics and open limitations are documented in `Output/week3_manifest.md`.

## Final Status

- Task 1: Completed
- Task 2: Completed
- Task 3: Completed
- Task 4: Completed
- Week 3 Checkpoint: PASS
- Blockers: None
