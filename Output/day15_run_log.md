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
