# Week 3 Checkpoint Manifest

## Project

- Project ID: P03
- Project: Space Mission Knowledge Graph
- Checkpoint: Week 3, Day 15
- Date: 11/12/2026
- Branch: project-implementation
- Base revision: f92a8bcdcb79274dbde5ad03e9bea1feeed2dadf
- Frozen implementation revision: 754ebb01af6d2bd4c5fe229077d39330df71ff84
- Checkpoint commit: Day 15 Task 3 - Validate replay outputs and reproducibility
- Selected model: linear_baseline

## Week 3 Implementation Summary

- Day 11: Model replay and neural comparison.
- Day 12: Typed graph reasoning and two-hop paths.
- Day 13: Integrated inference contract and replay.
- Day 14: Evidence guard and failure handling.
- Day 15: Fresh-process replay and checkpoint.

## Runtime Versions

- python: 3.11.9
- python_executable: C:\Users\cs212\Downloads\day 1 - python and data handling -20261123T052205Z-1-001\.venv\Scripts\python.exe
- numpy: 2.4.6
- pandas: 3.1.1
- platform: Windows-10-10.0.26300-SP0
- scikit-learn: 1.9.1
- joblib: 1.6.0
- scipy: 1.17.1

## Reproduction Command

Run from the project root using the Day 1 environment.

    python Output/run_day15_replay.py --inputs Output/day15_replay_inputs.jsonl --output Output/day15_replay_outputs.jsonl

## Replay Results

| Record ID | Scenario | Answer | Status |
|---|---|---|---|
| TRACE001 | normal_two_hop | ChaSTE | supported_candidate |
| D14_T007 | alternative_valid_path | Elemental composition | supported_candidate |
| D14_T002 | missing_second_edge | Insufficient evidence | insufficient_evidence |

## Source-backed Demonstration

### TRACE001

- Question: Which instrument on Vikram measures lunar temperature?
- Answer: ChaSTE
- Status: supported_candidate

Path: SC_VIKRAM -> INS_CHASTE -> OBS_LUNAR_TEMP
- Path confidence: 0.709084

**Hop 1**

- Edge ID: BE008
- Sentence ID: SENT005
- Passage: Lander payloads: Chandra’s Surface Thermophysical Experiment (ChaSTE) to measure the thermal conductivity and temperature
- Source: https://www.isro.gov.in/ISRO_EN/Chandrayaan3_Details.html

**Hop 2**

- Edge ID: BE002
- Sentence ID: SENT001
- Passage: Chandra’s Surface Thermophysical Experiment (ChaSTE) to measure the thermal conductivity and temperature
- Source: https://www.isro.gov.in/ISRO_EN/Chandrayaan3_Details.html

### D14_T007

- Question: What property does Pragyan investigate using its APXS instrument?
- Answer: Elemental composition
- Status: supported_candidate

Path: SC_PRAGYAN -> INS_APXS -> OBS_ELEMENTAL_COMP
- Path confidence: 0.861220

**Hop 1**

- Edge ID: BE010
- Sentence ID: SENT006
- Passage: Rover payloads: Alpha Particle X-ray Spectrometer (APXS) and Laser Induced Breakdown Spectroscope (LIBS)
- Source: https://www.isro.gov.in/ISRO_EN/Chandrayaan3_Details.html

**Hop 2**

- Edge ID: BE006
- Sentence ID: SENT004
- Passage: Alpha Particle X-ray Spectrometer (APXS) and Laser Induced Breakdown Spectroscope (LIBS) for deriving the elemental composition in the vicinity of landing site
- Source: https://www.isro.gov.in/ISRO_EN/Chandrayaan3_Details.html

### D14_T002

- Question: Which instrument on Vikram measures lunar temperature?
- Answer: Insufficient evidence
- Status: insufficient_evidence

- Controlled change: Remove BE002.
- Failure reason: Required graph edge is unavailable: OBS_LUNAR_TEMP
- No partial paths or evidence returned.

## Replay Metrics

- Replay validation: 3/3 (100%).
- Complete two-hop answers: 2/3 (66.67%).
- Expected-supported coverage: 2/2 (100%).
- Unsafe acceptances: 0.
- Unnecessary deferrals: 0.
- Historical exact output comparison: 1/1.
- Regression contract comparison: 2/2.
- Source evidence traceability: 4/4.

## Metric Denominator

The overall replay denominator contains three records,
including one intentionally unsupported missing-edge case.
Two records returned complete two-hop answers.

Among the two expected-supported records, both returned
complete source-backed answers.

These are controlled replay metrics, not unseen test accuracy.

## Reproducibility

- First output SHA-256: b1aa10e5cc15992ede9fd81177b328bd9393e107243dd8e8dbf43d347c77c67c
- Repeat output SHA-256: b1aa10e5cc15992ede9fd81177b328bd9393e107243dd8e8dbf43d347c77c67c
- Exact record match: PASS.
- Checksum match: PASS.
- Fresh-process execution: PASS.
- Original graph preservation: PASS.
- Fitted and supporting asset integrity: 21/21 PASS.

## Sealed Test Protection

- Sealed query SHA-256: 031efee06b137b1366351cbe59748f0734e37695eaa6c004d53eff423a4033d0
- Sealed model SHA-256: 57b80af0df32d057433b48390a0c6927ba336546b9984283daddadff12a8113d
- Integrity verification: PASS.
- Sealed test evaluation: Not performed.

## Checkpoint Artifacts

- Frozen artifacts: 57.
- Inventory: Output/day15_checkpoint_inventory.csv
- Replay inputs: Output/day15_replay_inputs.jsonl
- Replay outputs: Output/day15_replay_outputs.jsonl
- Comparison: Output/day15_replay_comparison.csv
- Metrics: Output/day15_replay_metrics.json
- Execution log: Output/day15_run_log.md
- Runtime versions: Output/day15_runtime_versions.json
- Sealed integrity: Output/day15_sealed_integrity.json

## Open Limitations

### L01 - Dataset size

The development partition contains only 26 candidate relation pairs.

Next step: Evaluate generalization using the approved held-out evaluation procedure.

### L02 - Semantic correctness

Source traceability does not guarantee semantic relation correctness. Day 12 identified P104 as a false positive.

Next step: Review semantic relation errors separately from structural evidence validation.

### L03 - Question interpretation

The current inference contract uses structured spacecraft, instrument and observable IDs.

Next step: Improve natural language entity resolution and question-to-graph mapping.

### L04 - Evaluation scope

Day 15 replay uses three selected historical and controlled development cases.

Next step: Do not interpret replay success as general model accuracy.

### L05 - Sealed evaluation

The sealed test partition remains unevaluated.

Next step: Preserve test protection until evaluation is explicitly authorized.

### L06 - Retrieval integration

The selected replay pipeline uses saved features and structured inputs. Lexical and dense indexes are retained as supporting assets.

Next step: Evaluate end-to-end retrieval integration separately.

### L07 - Sealed dataset

No carries examples in sealed model partition.

Next step: Address through the approved evaluation procedure.

### L08 - Sealed dataset

Complete two-hop evaluation is unavailable.

Next step: Address through the approved evaluation procedure.

### L09 - Sealed dataset

Original candidate-pair dataset contains held-out annotations.

Next step: Address through the approved evaluation procedure.

## Day 16 Handoff

- Reuse the frozen Week 3 implementation.
- Reload saved fitted assets without retraining.
- Replay the three documented representative inputs.
- Demonstrate both source passages for supported answers.
- Demonstrate safe missing-second-edge handling.
- Explain the replay metric denominators.
- Preserve sealed test protection.

## Checkpoint Status

All four Day 15 implementation tasks completed.

Week 3 checkpoint validation: PASS.
