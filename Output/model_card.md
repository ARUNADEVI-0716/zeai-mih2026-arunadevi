# Model Card — ASTRA-KG

Project: P03 Space Mission Knowledge Graph
Candidate: P03_D18_final_v1
Selected setting: B - Improved

## Intended use and decision supported

ASTRA-KG is a scientific knowledge and multi-hop reasoning
engine for answering structured space mission questions.

The system connects spacecraft, instruments and scientific
observables through two typed relationships:

Spacecraft -> carries -> Instrument -> measures -> Observable

An answer is returned only when the required graph path
and supporting source passages are available.

## Training sources, permissions and group splits

Data sources: Official NASA and ISRO mission references.

Dataset:
- Total annotated candidate pairs: 120
- Training: 73 pairs, families F02, F03 and F04
- Development: 26 pairs, family F01
- Sealed test: 21 pairs, family F05

Mission families are separated across partitions.
Gold relation labels are excluded from retrieval text.

Source attribution and reference URLs are retained.
Redistribution permissions have not been independently
verified. No explicit project license was identified.

## Baseline and selected model

Reference baseline: Linear relation classification model.
Comparison model: Neural MLP with architecture [61, 16, 3].

Development baseline accuracy: 88.46%.
Neural model development accuracy: 84.62%.

Selected candidate: Linear baseline with typed graph
reasoning, evidence validation, semantic validation and
alternative-path lookup.

Relation classes:
- carries
- measures
- unrelated

The final candidate was selected using development data.
No model retraining or post-sealed tuning was performed.

## Final metrics, sample counts and subgroup findings

| Metric | Result |
| --- | --- |
| Development relation accuracy | 100% (26/26) |
| Development macro F1 | 1.0000 |
| Complete two-hop development answers | 100% (4/4) |
| Missing-edge regression | 100% (6/6) |
| Necessary review rate | 100% |
| Unnecessary review rate | 0% |
| Supported answer preservation | 100% |
| Sealed relation accuracy | 100% (21/21) |
| Sealed macro F1 | 0.6667 |
| Sealed weighted F1 | 1.0000 |
| Sealed retrieval Hit@1 | 0.7500 |
| Sealed retrieval Hit@3 | 1.0000 |
| Sealed retrieval MRR@3 | 0.8542 |

The complete two-hop answer fraction uses all four
registered two-hop development questions as its denominator,
including questions that could not be answered.

Sealed class support:
- carries: 0
- measures: 12
- unrelated: 9

The sealed macro F1 includes all three registered classes,
including carries, which has no sealed examples.

Retrieval metrics use eight answerable sealed queries.
Four unsupported queries are not included in ranking metrics.

Retrieval evaluation measures evidence ranking rather
than end-to-end answer correctness.

## Failure cases and review behavior

Missing required input fields return invalid_input.

Missing required graph relationships return
insufficient_evidence unless an alternative valid path
is available.

Demonstration D19_DEMO001:
- Question: Which instrument on Vikram measures lunar temperature?
- Answer: ChaSTE
- Status: supported_candidate
- First evidence: SENT005
- Second evidence: SENT001

Demonstration D19_DEMO002:
- Removed second edge: BE002
- Answer: Insufficient evidence
- Status: insufficient_evidence

Both demonstrations passed all ten validation checks.

Known limitations:
- Small development and sealed evaluation cohorts.
- No carries examples in the sealed relation partition.
- Complete sealed two-hop evaluation is unavailable.
- Unsupported sealed retrieval rejection was not evaluated.
- Semantic validation uses clause-level heuristics.
- Evidence validation depends on annotated candidate pairs.
- Independent sealed semantic review remains pending.
- Arbitrary unseen mission questions are not guaranteed.
- Source redistribution permissions remain unverified.

## Runtime, revision and reproduction command

Python: 3.11.9
NumPy: 2.4.6
Pandas: 3.1.1
Scikit-learn: 1.9.1

Frozen implementation revision:
aa04d6d90c7aae1795033df83edb7d09dd714b3f

Frozen asset verification: 24/24 PASS.

Installation:

    python -m pip install -r requirements.txt

Standalone reproduction:

    python Output/run_day19_release.py --input Output/day19_sample_input.json --output Output/day19_observed_output.json

Expected output:
Output/day19_expected_output.json

Current-environment standalone replay: PASS.
Exact output match: True.

Clean-environment rehearsal: PASS.
Python version: 3.11.9.
Dependency installation: PASS.
Dependency compatibility: PASS.
Exact demonstration output agreement: 2/2.
Post-replay frozen asset integrity: 24/24 PASS.
Installation duration: 294.47 seconds.
Inference duration: 1.82 seconds.

Clean environment dependencies:
- NumPy: 2.4.6
- Pandas: 3.1.2
- Scikit-learn: 1.9.1
- SciPy: 1.17.1
- Joblib: 1.6.0
- JupyterLab: 4.7.0

Rehearsal evidence:
Output/day19_clean_run_log.md

Exact installed dependencies:
Output/day19_clean_requirements.txt

The optional Streamlit UI and retrieval-index rebuilding
were outside the clean-environment rehearsal scope.

The reproduction command does not retrain the model,
modify the frozen graph or rerun the sealed evaluation.
