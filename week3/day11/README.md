# Day 11 – Neural Relation Scoring

## Project Details

- **Project Title:** Space Mission Knowledge Graph
- **Project ID:** P03
- **Week:** 3
- **Day:** 11
- **Date:** 07/12/2026
- **Name:** Arunadevi M
- **Branch:** project-implementation

## Objective

Implement a neural relation classification model, compare its performance with the existing linear baseline and generate reproducible, source-traceable graph relationships.

## Tasks Completed

### Task 1 – Baseline Replay

- Reviewed the saved Day 10 model artifacts.
- Reused the frozen dataset splits and preprocessing.
- Reproduced three saved candidate-pair predictions.
- Verified baseline prediction reproducibility.

### Task 2 – Neural Relation Scoring

- Implemented a neural network using MLPClassifier.
- Trained the model using 73 training examples.
- Evaluated the model using 26 development examples.
- Saved model weights, configuration and preprocessing.
- Generated neural predictions and training loss history.

### Task 3 – Paired Model Evaluation

- Compared linear and neural models using identical development examples.
- Calculated accuracy, macro F1 and relation-wise metrics.
- Generated confusion matrices and performance comparison plots.
- Analysed prediction disagreements and incorrect classifications.

### Task 4 – Model Reload and Graph Generation

- Implemented a reusable neural model loader.
- Reproduced saved predictions without retraining.
- Generated 17 predicted neural graph edge records.
- Verified subject and object evidence spans.
- Evaluated exact directed graph triples.
- Prepared the next-day project handoff.

## Technologies Used

- Python 3.11
- Jupyter Notebook
- NumPy
- Pandas
- Scikit-learn
- Matplotlib
- Git and GitHub

## Neural Model Architecture

| Parameter | Value |
| --- | --- |
| Model | MLPClassifier |
| Input features | 61 |
| Hidden units | 16 |
| Output classes | 3 |
| Activation function | ReLU |
| Optimizer | Adam |
| Random seed | 7 |
| Training examples | 73 |
| Development examples | 26 |

## Model Performance

| Metric | Linear Baseline | Neural Model |
| --- | ---: | ---: |
| Accuracy | 88.46% | 84.62% |
| Macro F1 | 89.97% | 84.44% |
| Correct predictions | 23 | 22 |
| Graph edge records | 18 | 17 |

The linear baseline achieved better overall development performance. Both models are retained for further evaluation and comparison.

## Reproducibility Results

| Validation | Result |
| --- | --- |
| Baseline replay | PASS |
| Neural three-ID replay | 3/3 PASS |
| Neural development replay | 26/26 PASS |
| Maximum probability difference | 0.0 |
| Evidence traceability | PASS |
| Frozen dataset preservation | PASS |
| Sealed test evaluation | Not performed |

## Key Output Files

| File | Description |
| --- | --- |
| day11_baseline_replay.csv | Baseline replay results |
| neural_model/neural_weights.npz | Saved neural model weights |
| neural_model/config.json | Neural model configuration |
| neural_model/preprocessing.json | Feature preprocessing |
| neural_model/load_neural.py | Reusable neural model loader |
| neural_predictions.csv | Development predictions |
| neural_scores.csv | Neural evaluation metrics |
| neural_training_history.csv | Training loss history |
| paired_predictions.csv | Paired model predictions |
| model_comparison.csv | Model performance comparison |
| relation_comparison.csv | Relation-wise evaluation |
| neural_error_analysis.csv | Prediction error analysis |
| graph_comparison.csv | Directed graph evaluation |
| neural_edge_traceability.csv | Evidence verification |
| neural_edges.csv | Primary Day 11 deliverable |
| day11_run_log.md | Implementation and validation log |
| day12_handoff.json | Next-day project handoff |
| day12_handoff.md | Handoff documentation |

## Primary Deliverable

`Output/neural_edges.csv`

## Key Learnings

- Neural relation classification.
- Training and development performance evaluation.
- Fair comparison between linear and neural models.
- Model serialization and reproducible inference.
- Prediction error analysis.
- Directed graph evaluation and evidence traceability.

## Completion Status

- [x] Task 1 – Baseline Replay
- [x] Task 2 – Neural Relation Scoring
- [x] Task 3 – Paired Model Evaluation
- [x] Task 4 – Model Reload and Graph Generation

All four assigned tasks were completed successfully and pushed to the project-implementation branch on GitHub.
