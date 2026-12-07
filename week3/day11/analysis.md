# Day 11 – Neural Relation Scoring

## Objective

The main objective of today's work was to implement a neural relation classification model, compare its performance with the previously trained linear baseline, and generate graph relationships with traceable source evidence.

## Task 1 – Baseline Replay

I started by reviewing the Day 10 model artifacts and reproducing the saved baseline predictions. I used the same preprocessing, feature order, random seed and frozen dataset splits to maintain consistency.

I replayed three saved candidate pairs and verified that their predictions matched the previous results. I also reproduced all 26 development predictions successfully without retraining the baseline model.

## Task 2 – Neural Relation Model

I implemented a small neural network using MLPClassifier with 61 input features, 16 hidden units and three output classes: carries, measures and unrelated.

The model was trained using 73 training examples and evaluated using 26 development examples. I reused the existing training-fitted preprocessing to ensure a fair comparison with the linear baseline.

The neural model achieved 100% training accuracy and 84.62% development accuracy. I saved the trained weights, preprocessing configuration, predictions and training loss history for future use.

## Task 3 – Model Comparison and Error Analysis

I compared both models using the same development examples and evaluation metrics.

| Metric | Linear Baseline | Neural Model |
| --- | ---: | ---: |
| Accuracy | 88.46% | 84.62% |
| Macro F1 | 89.97% | 84.44% |
| Correct predictions | 23/26 | 22/26 |
| Incorrect predictions | 3/26 | 4/26 |

The linear baseline performed better overall. However, the neural model showed an improvement in the measures relation F1 score.

I also analysed the incorrect predictions and found that sentences containing multiple instruments and observables caused confusion between relationships. Some incorrect predictions had high confidence scores, which showed that confidence alone cannot guarantee prediction correctness.

The difference between training and development accuracy also indicates possible overfitting due to the limited training dataset.

## Task 4 – Neural Model Reload and Graph Generation

I developed a reusable model loader to reproduce neural predictions using the saved weights without retraining.

All three replay predictions and all 26 development predictions were reproduced successfully, with zero probability difference.

I generated 17 predicted graph edge records and verified their source references, entity identifiers and evidence spans.

During evidence validation, I encountered a column mismatch because the evidence map stored entity-level records instead of candidate-pair identifiers. I resolved this by validating subject and object evidence separately using entity identifiers, sentence identifiers and character offsets.

I also compared the unique directed graph triples produced by both models and identified false-positive and missing relationships.

## Key Findings

- The linear baseline performed better than the neural model on the current development dataset.
- Increasing model complexity does not always improve performance.
- A small training dataset can limit neural model generalization.
- Multi-entity sentences can introduce incorrect relationship predictions.
- Evidence traceability is important, but it does not guarantee semantic correctness.
- Saved model weights and preprocessing make predictions reproducible without retraining.

## What I Learned

Today's implementation helped me understand how neural networks can be applied to relation extraction and how to compare different models fairly using identical datasets.

I also learned how to save and reload neural network weights, analyse prediction errors, evaluate directed graph relationships and verify evidence traceability.

The most important learning was that a simpler model can sometimes perform better than a more complex model, especially when the available training data is limited.

## Limitations

- The training dataset contains only 73 candidate pairs.
- Development evaluation covers a single mission family.
- The neural model shows possible overfitting.
- Predicted relationships require further semantic review.
- Sealed test data has not been evaluated.

## Conclusion

All four assigned tasks were implemented successfully. The required model artifacts, evaluation reports, graph edges and next-day handoff files were generated.

The linear baseline remains the better-performing model on the current development dataset, while the neural model provides an additional approach for future experimentation.

## Status

All four tasks completed and pushed to the project-implementation branch on GitHub.

## Blockers

No blockers.
