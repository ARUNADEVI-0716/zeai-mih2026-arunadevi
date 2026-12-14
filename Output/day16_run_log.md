# Day 16 - Benchmark and Diagnose

## Project

P03 - Space Mission Knowledge Graph

## Objective

Evaluate the frozen Day 15 candidate against the
original Day 10 baseline using the same development
cohort and identify the highest-priority failure.

## Revisions

- Day 16 base revision: 6b40cd711d187f01c5b0f003499d3c9ec2243b6f
- Frozen candidate revision: 754ebb01af6d2bd4c5fe229077d39330df71ff84

## Evaluation Cohort

- Split: Development
- Family: F01
- Relation records: 26
- Unique gold triples: 11
- Structured two-hop questions: 4
- Training overlap: 0
- Sealed overlap: 0

## Execution Commands

Execute the complete benchmark notebook:

python -m jupyter nbconvert --to notebook --execute Practice/day16_workbook.ipynb --output day16_replay.ipynb --output-dir "$env:TEMP"

Execute the frozen demonstration:

python Output/run_day15_replay.py --inputs Output/day15_replay_inputs.jsonl --output Output/day16_demo_outputs.jsonl

## Benchmark Results

| Model | Accuracy | Macro F1 | Triple F1 |
|---|---:|---:|---:|
| Day 10 linear baseline | 0.884615 | 0.899749 | 0.880000 |
| Day 11 neural | 0.846154 | 0.844444 | 0.833333 |
| Day 15 frozen candidate | 0.961538 | 0.966583 | 0.956522 |

The frozen candidate correctly classified 25 of
26 development records.

Accuracy improved by 7.69 percentage points
compared with the original linear baseline.

## Group-wise Results

- carries: 6/6 correct
- measures: 9/9 correct
- unrelated: 10/11 correct

The unrelated class improved from 72.73% to 90.91%.

Improved records: P015 and P108.

Regressed records: None.

Remaining failure: P104.

## Two-Hop Evaluation

Numerator: 4 complete supported answers.

Denominator: All four locked structured development
questions, including incomplete or unanswered cases.

Result: 4/4 = 100%.

Question IDs: DEV005, DEV006, DEV007, DEV008.

The baseline and neural component-off configurations
do not perform graph joining.

The result does not represent end-to-end natural
language question-answering accuracy.

## Retrieval Reference

Historical dense Hit@3: 8/8 = 100%.

Historical lexical Hit@3: 5/8 = 62.5%.

There are 12 registered development queries,
including 8 answerable and 4 unsupported queries.

Retrieval metrics were recomputed from saved results.
Fresh retrieval execution was not performed.

## Demonstration Results

### TRACE001

Question: Which instrument on Vikram measures
lunar temperature?

Observed answer: ChaSTE.

Status: supported_candidate.

Evidence: SENT005 and SENT001.

Graph edges: BE008 and BE002.

### D14_T007

Observed answer: Elemental composition.

Status: supported_candidate.

An alternative valid evidence path was preserved.

### D14_T002

Observed answer: Insufficient evidence.

Status: insufficient_evidence.

Reason: Required graph edge is unavailable:
OBS_LUNAR_TEMP.

All three fresh responses matched the frozen outputs.

## Highest-Priority Failure

Record: P104.

Incorrect relationship: ChaSTE measures seismicity.

Correct instrument: ILSA.

Primary failure: Semantic relation classification.

Contributing limitation: Graph decision logic does
not establish clause-level semantic support.

## Interpretation

Structural graph validation corrected two invalid
relationships without introducing new errors.

However, a structurally valid relationship may
still be semantically incorrect.

Day 17 should investigate relation-aware semantic
evidence validation while preserving valid edges.

## Protection and Reproducibility

- Frozen input fingerprints: 11/11 PASS.
- Sealed query checksum: PASS.
- Sealed model checksum: PASS.
- Fresh demonstration: 3/3 PASS.
- Original graph preserved.
- No model retraining.
- No decision logic modification.
- No sealed test evaluation.

## Limitations

- Small development cohort.
- Only four structured two-hop questions.
- Preselected spacecraft, instrument and observable IDs.
- Retrieval metrics are historical reference results.
- Semantic correctness is not guaranteed by source traceability.
- Individual feature contributions for P104 were not isolated.
- Sealed performance remains unevaluated.

## Status

Day 16 benchmark execution completed.

Final notebook replay and Git submission pending.
