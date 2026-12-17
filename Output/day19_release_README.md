# ASTRA-KG — Release Candidate Guide

## Overview

ASTRA-KG answers structured space mission questions
using relation classification, typed graph reasoning,
semantic validation and source evidence verification.

Candidate: P03_D18_final_v1
Selected model: linear_baseline
Selected setting: B - Improved

## Setup

Recommended Python version: 3.11.9

From the repository root:

    python -m venv .venv

Windows PowerShell activation:

    .venv/Scripts/Activate.ps1

Install core dependencies:

    python -m pip install -r requirements.txt

## Run the final candidate

    python Output/run_day19_release.py --input Output/day19_sample_input.json --output Output/day19_observed_output.json

No model retraining or sealed evaluation is required.

## Sample input

Record ID: D19_DEMO001

Question:
Which instrument on Vikram measures lunar temperature?

Spacecraft ID: SC_VIKRAM
Observable ID: OBS_LUNAR_TEMP

## Expected output

Answer: ChaSTE
Status: supported_candidate

Reasoning:

    Vikram -> carries -> ChaSTE
    ChaSTE -> measures -> Lunar temperature

Both source passages and their reference URLs are
included in the JSON response.

## Missing second-edge demonstration

Record ID: D19_DEMO002

The measurement edge BE002 is removed from a temporary
graph copy.

Expected answer: Insufficient evidence
Expected status: insufficient_evidence

The original graph remains unchanged.

## Final evaluation results

| Metric | Result |
| --- | --- |
| Development relation accuracy | 26/26 (100%) |
| Development macro F1 | 1.0000 |
| Complete two-hop development answers | 4/4 (100%) |
| Missing-edge regression | 6/6 (100%) |
| Sealed relation accuracy | 21/21 (100%) |
| Sealed macro F1 | 0.6667 |
| Frozen asset integrity | 24/24 PASS |
| Demonstration validation | 10/10 PASS |
| Standalone replay | 2/2 exact match |

Two-hop coverage denominator:
All four registered two-hop development questions,
including unanswered questions.

## Optional Streamlit interface

    python -m pip install -r requirements-ui.txt
    python -m streamlit run app.py

The standalone release command is the verified final
candidate demonstration. UI equivalence is not established
by the Day 19 standalone replay.

## Release files

- Output/model_card.md
- Output/day19_release_inventory.csv
- Output/day19_sample_input.json
- Output/day19_expected_output.json
- Output/day19_demo_validation.csv
- Output/run_day19_release.py
- Output/day18_final_candidate.json
- Output/day18_final_summary.json

## Limitations

The system uses a limited annotated mission dataset.
Semantic validation is heuristic.

The sealed partition has no carries examples.
Complete sealed two-hop evaluation is unavailable.
Unsupported sealed retrieval rejection was not evaluated.

NASA and ISRO source attribution is retained.
Redistribution permissions remain unverified.

Refer to Output/model_card.md for detailed limitations.

## Reproducibility status

Current-environment standalone replay: PASS.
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
