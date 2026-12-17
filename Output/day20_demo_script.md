# Day 20 — ASTRA-KG Demonstration Script

## 1. Project introduction

My project is ASTRA-KG, a Space Mission Knowledge Graph
that answers scientific questions using relation
classification, graph reasoning and source evidence.

The selected final candidate uses the linear baseline
with typed graph reasoning, evidence validation,
semantic validation and alternative-path lookup.

## 2. Execute the packaged candidate

From the repository root, run:

    python Output/run_day19_release.py --input Output/day19_sample_input.json --output Output/day19_observed_output.json

## 3. Demonstration 1 — Supported two-hop answer

Record ID: D19_DEMO001

Question:
Which instrument on Vikram measures lunar temperature?

Expected answer: ChaSTE
Expected status: supported_candidate

Reasoning path:

    Vikram -> carries -> ChaSTE
    ChaSTE -> measures -> Lunar temperature

First edge: BE008
Second edge: BE002

First evidence ID: SENT005
Second evidence ID: SENT001

First source passage:
Lander payloads: Chandra's Surface Thermophysical
Experiment (ChaSTE) to measure the thermal conductivity
and temperature.

Second source passage:
Chandra's Surface Thermophysical Experiment (ChaSTE)
to measure the thermal conductivity and temperature.

Source:
https://www.isro.gov.in/ISRO_EN/Chandrayaan3_Details.html

Show both evidence passages from the generated JSON.

Explanation:
The answer is supported because both graph relationships
and their corresponding source evidence are available.

## 4. Demonstration 2 — Missing second edge

Record ID: D19_DEMO002

Remove measurement edge BE002 from a temporary graph copy.

Expected answer: Insufficient evidence
Expected status: insufficient_evidence

Explanation:
The spacecraft-to-instrument relationship alone is
not sufficient to answer the question. Since the required
measurement relationship is missing and no valid
alternative path exists, the system rejects the answer.

The original graph remains unchanged.

## 5. Explain final metrics

Development relation accuracy: 26/26 (100%).
Development macro F1: 1.0000.
Complete two-hop development answers: 4/4 (100%).
Missing-edge regression: 6/6 PASS.
Sealed relation accuracy: 21/21 (100%).
Sealed macro F1: 0.6667.

Two-hop answer fraction:

    Number of registered two-hop questions answered
    with both supported hops
    divided by
    Total registered two-hop development questions

    = 4 / 4 = 100%

The denominator includes unanswered questions.
It is not the number of relation pairs or retrieval queries.

The sealed macro F1 is lower because the registered
carries class has no examples in the sealed partition
and is included in the three-class macro average.

## 6. Explain reproducibility

The packaged candidate was installed and executed in
a fresh Python 3.11.9 virtual environment.

Both demonstration scenarios matched the saved expected
outputs exactly.

Clean dependency installation: PASS.
Clean inference execution: PASS.
Exact output agreement: 2/2.
Frozen asset integrity: 24/24 PASS.

No retraining or sealed reevaluation was performed.

## 7. Conclusion

The project demonstrates evidence-supported two-hop
reasoning and safe handling of missing graph relationships.

The standalone inference package is reproducible in
a clean environment.

The limited dataset, heuristic semantic validation,
unavailable complete sealed two-hop evaluation and
unverified UI equivalence remain known limitations.
