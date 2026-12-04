# Development Error Review

## Predictor and reference revisions

- NumPy linear classifier: baseline_v1
- Reference: Training majority class
- Development denominator: 26
- Development family: F01
- Sealed test: Not evaluated

## Observed counts

- Classification errors: 3
- Misdirected edges: 0
- Gold unrelated pairs: 11
- Unrelated classification errors: 3

## Case 1 - Alternative observed error


- Pair ID: P015
- Subject: SC_VIKRAM
- Object: OBS_LUNAR_TEMP
- Actual relation: unrelated
- Reference prediction: unrelated
- Linear prediction: measures
- Confidence: 0.5094
- Sentence ID: SENT005
- Evidence: Lander payloads: Chandra’s Surface Thermophysical Experiment (ChaSTE) to measure the thermal conductivity and temperature
- Source: https://www.isro.gov.in/ISRO_EN/Chandrayaan3_Details.html


Analysis: No exact reversed gold triple was observed. This case illustrates another relation-classification error.

## Case 2 - Unrelated pair


- Pair ID: P015
- Subject: SC_VIKRAM
- Object: OBS_LUNAR_TEMP
- Actual relation: unrelated
- Reference prediction: unrelated
- Linear prediction: measures
- Confidence: 0.5094
- Sentence ID: SENT005
- Evidence: Lander payloads: Chandra’s Surface Thermophysical Experiment (ChaSTE) to measure the thermal conductivity and temperature
- Source: https://www.isro.gov.in/ISRO_EN/Chandrayaan3_Details.html


Analysis: The model emitted a positive relation for an unrelated candidate pair.

## Limitation and Day 11 experiment

Binary bag-of-words discards word order and the linear classifier cannot directly learn nonlinear interactions between entity types and contextual words. On Day 11, test a small neural classifier using the same features and frozen splits.


## Reload comparison

Three fixed development IDs:
['P001', 'P002', 'P003']

Original and reloaded predictions matched.

pair_id original_prediction reloaded_prediction  prediction_match  max_probability_difference
   P001            measures            measures              True                         0.0
   P002            measures            measures              True                         0.0
   P003           unrelated           unrelated              True                         0.0

All 26 development predictions were also
reproduced without refitting.

Result: PASS.
