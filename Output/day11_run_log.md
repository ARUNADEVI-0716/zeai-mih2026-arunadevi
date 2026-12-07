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
