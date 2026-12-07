# Day 11 - Train the Core Model

## Project
P03 - Space Mission Knowledge Graph

## Environment
- Python: 3.11.9
- Environment: Reused Day 1 virtual environment
- Interface: Jupyter Lab
- Branch: project-implementation
- Input revision: 0cf0820ddd73dac7c07769152b7cbeb6491c3006

## Task 1 - Baseline Replay

### Configuration
- Baseline: baseline_v1
- Run ID: P03_D10_linear_v1
- Seed: 7
- Split version: Day9-v1.0
- Data version: Day8-0eda8ac
- Replay IDs: P001, P002, P003

### Results
- Replay predictions matched: 3/3
- Validation checks: 10/10
- Maximum probability difference: 0.0000000000
- Baseline accuracy: 0.884615
- Baseline macro F1: 0.899749

### Commands and procedure
- Loaded saved baseline weights and preprocessing.
- Applied the frozen feature transformation.
- Replayed three saved development IDs.
- Compared labels, confidence and class probabilities.

### Interpretation
The saved linear model reproduces its previous predictions.
The baseline is suitable for paired comparison with the
Day 11 neural relation scorer.

### Outputs
- day11_baseline_replay.csv
- day11_task1_summary.json

### Leakage control
Only saved development examples were replayed.
Sealed test data was not evaluated.

### Status
PASS

## Task 2 - Neural Relation Scoring

### Model configuration
- Model: MLPClassifier
- Architecture: 61 -> 16 -> 3
- Hidden activation: ReLU
- Optimizer: Adam
- Seed: 7
- Training samples: 73
- Development samples: 26
- Training iterations: 288
- Final training loss: 0.01132106
- Training time: 1.9581 seconds

### Results
- Training accuracy: 1.000000
- Training macro F1: 1.000000
- Development accuracy: 0.846154
- Development macro F1: 0.844444
- Correct development predictions: 22/26

### Validation
- Frozen artifact checks: 13/13 PASS
- Split integrity checks: 10/10 PASS
- Feature merge and encoding: PASS
- Baseline development replay: 26/26 PASS
- Saved weight consistency: PASS
- Baseline artifacts preserved: PASS
- Sealed test data not evaluated

### Interpretation
The neural model achieved perfect training accuracy but
lower development accuracy and macro F1 than the linear
baseline. This suggests possible overfitting on the small
training dataset. The experiment is retained for fair
paired comparison in Task 3.

### Outputs
- neural_model/neural_weights.npz
- neural_model/preprocessing.json
- neural_model/feature_order.json
- neural_model/config.json
- neural_predictions.csv
- neural_scores.csv
- neural_training_history.csv
- neural_training_loss.png

### Status
PASS

## Task 3 - Paired Model Evaluation

### Evaluation setup
- Identical development examples: 26
- Development family: F01
- Split version: Day9-v1.0
- Baseline run: P03_D10_linear_v1
- Neural run: P03_D11_neural_v1
- Sealed test data not evaluated

### Results
- Linear accuracy: 0.884615
- Neural accuracy: 0.846154
- Linear macro F1: 0.899749
- Neural macro F1: 0.844444
- Accuracy difference: -3.8462 percentage points
- Macro F1 difference: -5.5305 percentage points

### Paired outcomes
- Both correct: 22
- Neural only correct: 0
- Linear only correct: 1
- Both incorrect: 3
- Models agree: 24
- Models disagree: 2

### Error analysis
- P015: Indirect measurement relation confusion.
- P101: Implicit payload relationship missed by neural model.
- P104: Incorrect cross-instrument measurement association.
- P108: Spacecraft and measured-property relation confusion.

### Interpretation
The linear baseline performs better overall on the
frozen development split. The neural model improves
measures-class F1 by reducing false positives but
introduces a regression in carries classification.

Perfect training accuracy and lower development
accuracy suggest possible overfitting. The small
dataset and single development mission family limit
the strength of the generalization conclusions.

### Future improvements
- Relation-specific entity-type constraints.
- Clause-aware evidence extraction.
- Contextual feature representation.
- Additional training examples.
- Confidence calibration.

### Validation
- Evaluation checks: 13/13
- Generated artifacts: 11
- Frozen artifacts preserved.
- No model retraining or development-based tuning.

### Status
PASS

## Task 4 - Neural Model Reload and Graph Generation

### Model reload
- Model version: neural_v1
- Architecture: 61 -> 16 -> 3
- Seed: 7
- Replay IDs: P001, P002, P003
- Replay predictions matched: 3/3
- Full development predictions reproduced: 26/26
- Maximum probability difference: 0.0

### Neural graph generation
- Edge records: 17
- Carries records: 6
- Measures records: 11
- Unique directed triples: 13
- False-positive triples: 3
- Missing triples: 1
- Verified endpoint evidence: 34/34

### Validation
- Graph validation checks: 19/19
- Baseline weights preserved.
- Frozen dataset artifacts preserved.
- Sealed test data not evaluated.
- Model reload completed without retraining.

### Limitations
Predicted graph edges require semantic review.
Evidence traceability does not establish relation correctness.
The neural model performs below the linear baseline overall
on the development split.

### Primary deliverable
Output/neural_edges.csv

### Status
PASS

## Day 11 Final Status

All four implementation tasks completed.
