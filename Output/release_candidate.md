# ASTRA-KG — Release Candidate

Project ID: P03
Project Title: Space Mission Knowledge Graph
Day: 19
Candidate ID: P03_D18_final_v1
Selected setting: B - Improved
Release status: READY FOR DAY 20 DEMONSTRATION

## Frozen implementation

Frozen revision:
aa04d6d90c7aae1795033df83edb7d09dd714b3f

Selected model: linear_baseline

Enabled components:
- Typed graph reasoning
- Evidence validation
- Semantic validation
- Alternative-path lookup

No model retraining or post-sealed tuning was performed.

## Installation

Python version: 3.11.9

    python -m venv .venv
    .venv/Scripts/Activate.ps1
    python -m pip install -r requirements.txt

## End-to-end inference command

    python Output/run_day19_release.py --input Output/day19_sample_input.json --output Output/day19_observed_output.json

Expected output:
Output/day19_expected_output.json

## Demonstration records

### D19_DEMO001 — Supported two-hop answer

Question:
Which instrument on Vikram measures lunar temperature?

Observed answer: ChaSTE
Observed status: supported_candidate

Reasoning:
Vikram -> carries -> ChaSTE -> measures -> Lunar temperature

Edge IDs: BE008, BE002
Evidence IDs: SENT005, SENT001

Both source passages are available in the output.

Interpretation:
The answer is supported by both typed graph relationships
and their corresponding source evidence.

### D19_DEMO002 — Missing second edge

Removed edge: BE002

Observed answer: Insufficient evidence
Observed status: insufficient_evidence

Interpretation:
The required second relationship is unavailable.
The system correctly rejects the unsupported answer.
The original graph remains unchanged.

## Final metrics

| Metric | Result |
| --- | --- |
| Development relation accuracy | 26/26 (100%) |
| Development macro F1 | 1.0000 |
| Complete two-hop development answers | 4/4 (100%) |
| Missing-edge regression | 6/6 PASS |
| Necessary review rate | 100% |
| Unnecessary review rate | 0% |
| Supported answer preservation | 100% |
| Sealed relation accuracy | 21/21 (100%) |
| Sealed macro F1 | 0.6667 |
| Sealed weighted F1 | 1.0000 |
| Sealed retrieval Hit@1 | 0.7500 |
| Sealed retrieval Hit@3 | 1.0000 |
| Sealed retrieval MRR@3 | 0.8542 |

## Two-hop answer denominator

The fraction of answers with two supported hops is
calculated over all four registered two-hop development
questions, including unanswered questions.

Complete supported answers / Registered questions
= 4 / 4 = 100%.

Complete sealed two-hop evaluation is unavailable.

## Clean-environment rehearsal

Python version: 3.11.9
System site packages: Disabled
Dependency installation: PASS
Dependency compatibility: PASS
Installation duration: 294.47 seconds
Inference duration: 1.82 seconds
Inference exit code: 0
Expected scenarios: 2
Observed scenarios: 2
Exact output agreement: 2/2
Frozen asset integrity: 24/24 PASS

Clean-run log:
Output/day19_clean_run_log.md

Exact installed dependencies:
Output/day19_clean_requirements.txt

## Release documentation

- Output/day19_release_inventory.csv
- Output/day19_release_README.md
- Output/model_card.md
- Output/day19_sample_input.json
- Output/day19_expected_output.json
- Output/run_day19_release.py
- Output/day19_demo_validation.csv
- Output/day19_clean_observed_output.json
- Output/day19_clean_comparison.csv
- Output/day19_post_replay_integrity.csv
- Output/day19_clean_run_log.md
- Output/day19_known_limitations.md
- Output/day20_demo_script.md

## Known limitations

The dataset and evaluation cohorts are limited.
The sealed partition contains no carries examples.
Complete sealed two-hop evaluation is unavailable.
Unsupported sealed retrieval rejection was not evaluated.
Semantic validation uses clause-level heuristics.
Evidence validation depends on annotated candidate pairs.
Source redistribution permissions remain unverified.

The optional Streamlit UI and retrieval-index rebuilding
were outside the clean-environment rehearsal scope.

See Output/day19_known_limitations.md for details.

## Final release decision

The standalone inference candidate is ready for the
Day 20 demonstration.

Both demonstration scenarios reproduced their saved
expected outputs exactly in a fresh environment.

The frozen implementation remains unchanged.
The sealed evaluation was not rerun.

Release verification: PASS
