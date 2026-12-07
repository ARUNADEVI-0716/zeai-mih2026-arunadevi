# P03 - Day 12 Handoff

## Completed Day
Day 11 - Neural Relation Scoring

## Completed Work
- Replayed the saved linear baseline.
- Trained a small neural relation classifier.
- Preserved training-fitted preprocessing.
- Compared both models on identical development IDs.
- Analysed prediction disagreements and shared errors.
- Reloaded saved neural weights without retraining.
- Generated source-traceable neural graph edges.

## Development Results

| Metric | Linear baseline | Neural model |
|---|---:|---:|
| Accuracy | 88.46% | 84.62% |
| Macro F1 | 89.97% | 84.44% |
| Correct predictions | 23/26 | 22/26 |
| Edge records | 18 | 17 |

## Reproducibility
- Three-ID replay: PASS
- Full development reload: PASS
- Maximum probability difference: 0.0
- Graph validation: 19/19

## Important Artifacts
- Output/neural_model/neural_weights.npz
- Output/neural_model/preprocessing.json
- Output/neural_model/load_neural.py
- Output/neural_predictions.csv
- Output/neural_scores.csv
- Output/model_comparison.csv
- Output/neural_error_analysis.csv
- Output/graph_comparison.csv
- Output/neural_edges.csv
- Output/neural_edge_traceability.csv

## Current Recommendation
The linear baseline remains the stronger model on the
development split. Retain both models for future comparison.

## Pending Review
- Semantic correctness of predicted edges.
- False-positive and missing graph triples.
- Sealed test evaluation when authorized.

## Constraints
- Preserve frozen dataset splits.
- Do not overwrite baseline artifacts.
- Do not use sealed test data for tuning.
- Follow the actual Day 12 project requirements.

## Status
PASS
