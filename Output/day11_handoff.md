# Day 11 Handoff

Project: Space Mission Knowledge Graph

Baseline version: baseline_v1

## Frozen inputs

- Training pairs: 73
- Development pairs: 26
- Sealed pairs: 21
- Encoded features: 61

## Baseline artifacts

- baseline_edges.csv
- baseline_predictions.csv
- reference_predictions.csv
- linear_predictions.csv
- metrics.csv
- error_review.md
- model/baseline_weights.npz
- model/preprocessing.json
- model/feature_order.json
- model/config.json
- model/load_baseline.py
- model/development_ids.csv

## Reproducibility

Three replay IDs: ['P001', 'P002', 'P003']

All three replay predictions matched.

All 26 development predictions reproduced
without refitting.

## Retrieval baseline

Day 9 development hit@3: 1.0

## Baseline scores

             model                  metric     value  evaluated_count class_or_k development_split            run_id
majority_reference                accuracy  0.423077               26        all               dev P03_D10_linear_v1
majority_reference                macro_f1  0.198198               26        all               dev P03_D10_linear_v1
      numpy_linear                accuracy  0.884615               26        all               dev P03_D10_linear_v1
      numpy_linear                macro_f1  0.899749               26        all               dev P03_D10_linear_v1
majority_reference complete_triple_matches  0.000000               11        all               dev P03_D10_linear_v1
majority_reference               triple_f1  0.000000               11        all               dev P03_D10_linear_v1
      numpy_linear complete_triple_matches 11.000000               11        all               dev P03_D10_linear_v1
      numpy_linear               triple_f1  0.880000               11        all               dev P03_D10_linear_v1

## Limitation to test

Binary bag-of-words discards word order and the linear classifier cannot directly learn nonlinear interactions between entity types and contextual words. On Day 11, test a small neural classifier using the same features and frozen splits.

## Next working day

Train a neural relation classifier using the same
frozen development IDs and compare macro-F1 and
complete directed triple matches.

Next primary output: neural_edges.csv.

Keep the final test set sealed.
