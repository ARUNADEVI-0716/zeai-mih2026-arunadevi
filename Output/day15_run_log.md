# Day 15 - Fresh Process Execution Log

## Project

P03 - Space Mission Knowledge Graph

## Base Revision

f92a8bcdcb79274dbde5ad03e9bea1feeed2dadf

## Selected Model

linear_baseline

## Runtime Versions

- python: 3.11.9
- python_executable: C:\Users\cs212\Downloads\day 1 - python and data handling -20261123T052205Z-1-001\.venv\Scripts\python.exe
- numpy: 2.4.6
- pandas: 3.1.1
- platform: Windows-10-10.0.26300-SP0
- scikit-learn: 1.9.1
- joblib: 1.6.0
- scipy: 1.17.1

## Execution Command

"C:\Users\cs212\Downloads\day 1 - python and data handling -20261123T052205Z-1-001\.venv\Scripts\python.exe" C:\Users\cs212\Downloads\zeai-mih2026-arunadevi\Output\run_day15_replay.py --inputs C:\Users\cs212\Downloads\zeai-mih2026-arunadevi\Output\day15_replay_inputs.jsonl --output C:\Users\cs212\Downloads\zeai-mih2026-arunadevi\Output\day15_replay_outputs.jsonl

## Portable Command

python Output/run_day15_replay.py --inputs Output/day15_replay_inputs.jsonl --output Output/day15_replay_outputs.jsonl

## Standard Output

Record ID: TRACE001
Scenario: normal_two_hop
Status: supported_candidate
Answer: ChaSTE
Evidence IDs: ['SENT005', 'SENT001']
--------------------------------------------------
Record ID: D14_T007
Scenario: alternative_valid_path
Status: supported_candidate
Answer: Elemental composition
Evidence IDs: ['SENT006', 'SENT004']
--------------------------------------------------
Record ID: D14_T002
Scenario: missing_second_edge
Status: insufficient_evidence
Answer: Insufficient evidence
Evidence IDs: []
--------------------------------------------------
Records replayed: 3
Fresh-process execution: COMPLETE

## Standard Error

No errors

## Exit Code

0


## Interpretation

The saved linear model was successfully loaded
in a fresh Python process.

TRACE001 returned ChaSTE with both source passages.

D14_T007 retained a complete alternative path
and returned Elemental composition.

D14_T002 returned insufficient evidence after
the required second edge was removed.

The original graph and source records were preserved.

Detailed expected-versus-observed comparison
will be performed in Task 3.

No model retraining or sealed test evaluation
was performed.


## Task 3 - Expected vs Observed Comparison

- Replay records compared: 3
- Successful comparisons: 3
- Historical full-output matches: 1/1
- Regression contract matches: 2/2
- Complete two-hop answers: 2
- Overall two-hop coverage: 2/3
- Expected-supported coverage: 2/2
- Unsafe acceptances: 0
- Unnecessary deferrals: 0
- Source evidence records verified: 4
- Unexpected differences: 0
- Corrective graph changes: Not required

## Repeated Execution Command

"C:\Users\cs212\Downloads\day 1 - python and data handling -20261123T052205Z-1-001\.venv\Scripts\python.exe" C:\Users\cs212\Downloads\zeai-mih2026-arunadevi\Output\run_day15_replay.py --inputs C:\Users\cs212\Downloads\zeai-mih2026-arunadevi\Output\day15_replay_inputs.jsonl --output C:\Users\cs212\Downloads\zeai-mih2026-arunadevi\Output\day15_repeat_replay_outputs.jsonl

## Repeated Execution Output

Record ID: TRACE001
Scenario: normal_two_hop
Status: supported_candidate
Answer: ChaSTE
Evidence IDs: ['SENT005', 'SENT001']
--------------------------------------------------
Record ID: D14_T007
Scenario: alternative_valid_path
Status: supported_candidate
Answer: Elemental composition
Evidence IDs: ['SENT006', 'SENT004']
--------------------------------------------------
Record ID: D14_T002
Scenario: missing_second_edge
Status: insufficient_evidence
Answer: Insufficient evidence
Evidence IDs: []
--------------------------------------------------
Records replayed: 3
Fresh-process execution: COMPLETE

## Reproducibility

- First execution SHA-256: b1aa10e5cc15992ede9fd81177b328bd9393e107243dd8e8dbf43d347c77c67c
- Repeated execution SHA-256: b1aa10e5cc15992ede9fd81177b328bd9393e107243dd8e8dbf43d347c77c67c
- Exact record match: True
- Checksum match: True
- Exit code: 0

## Interpretation

All three replay records matched their expected results.

The overall two-hop coverage is 2/3 because the replay
set contains one intentionally unsupported record.

Both expected-supported records returned complete
two-hop answers with source evidence.

The missing second edge was handled safely.

Both fresh-process executions produced identical outputs.

These results demonstrate controlled replay stability,
not unseen test performance.

No sealed test evaluation was performed.


## Task 4 - Week 3 Checkpoint

- Frozen implementation revision: 754ebb01af6d2bd4c5fe229077d39330df71ff84
- Branch: project-implementation
- Checkpoint artifacts: 57
- Replay validation: 3/3 PASS
- Source evidence traceability: 4/4 PASS
- Deterministic replay: PASS
- Sealed query integrity: PASS
- Sealed model integrity: PASS
- Open limitations documented: 9
- Week 3 manifest: Output/week3_manifest.md
- Day 16 handoff: Output/day15_handoff.json

The verified implementation revision was frozen.

Replay inputs, outputs, metrics, artifact fingerprints
and remaining limitations were documented.

The sealed test set was not evaluated.

All four Day 15 implementation tasks completed.

Final checkpoint validation: PASS
