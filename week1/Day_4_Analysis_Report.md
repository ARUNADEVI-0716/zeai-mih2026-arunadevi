# Day 4 – Deep Learning and Generative AI

## Objective

To understand neural network training, model evaluation,
learning rates, prompt engineering and evidence-based
answer verification.

## Task 1 – Neural Network Training

- Reused the Day 3 dataset, data splits and preprocessing pipeline.
- Trained two MLP classifiers with hidden layers of 8 and 4 neurons.
- Compared two learning rates using development Macro-F1 scores.

| Learning Rate | Iterations | Development Macro-F1 |
|---|---:|---:|
| 0.001 | 200 | 0.6473 |
| 0.01 | 116 | 0.6664 |

### Observations

- The learning rate of 0.001 resulted in gradual loss reduction.
- A convergence warning occurred after reaching 200 iterations.
- The learning rate of 0.01 reduced training loss faster and
  completed training in 116 iterations without a warning.
- The model with learning rate 0.01 was selected based on its
  higher development Macro-F1 score.

The selected model was saved as `neural.joblib`.

## Task 2 – Baseline and Neural Network Comparison

Evaluated both models using the same 72 final test records.

| Model | Accuracy | Macro-F1 |
|---|---:|---:|
| Logistic Regression | 66.67% | 0.6656 |
| Neural Network | 80.56% | 0.8050 |

The neural network correctly classified 58 records, whereas
Logistic Regression correctly classified 48 records.

The neural network improved accuracy by 13.89 percentage points.

### Disagreement Analysis

Record ID: 21

- left_ink: 144.0
- right_ink: 160.0
- Actual label: 1
- Logistic prediction: 1
- Neural prediction: 0

Logistic Regression correctly predicted class 1 with a
probability of 55.10%, while the neural network incorrectly
predicted class 0 with a probability of 70.31%.

This demonstrated that higher prediction confidence does
not always guarantee correctness.

The neural network performed better overall, although
Logistic Regression remains simpler and more interpretable.

## Task 3 – Prompt Engineering

Compared two prompt instructions using the same evidence
cards and reviewed three supplied candidate responses.

| Trial | Response | Judgment |
|---|---|---|
| A | Wednesday [P01] | Wrong field |
| B | Friday [P01] | Supported |
| B-unsupported | Insufficient evidence | Correct abstention |

Prompt A confused the invoice issue date with the due date,
despite citing the correct evidence card.

Prompt B correctly identified the requested due date.

The unsupported question demonstrated the importance of
abstaining when the required information is unavailable.

The exercise was conducted in offline candidate review mode.
No live language model was executed.

## Task 4 – Evidence Review and Prompt Selection

Manually verified the candidate responses against their
original evidence cards and source locators.

Learned that an answer should be accepted only when:

- The requested information is available in the evidence.
- The answer matches the exact requested field.
- The cited card ID is correct.
- The original source locator is verified.
- Exact supporting words can be identified.

Prompt B was selected based on its supplied candidate responses.

A reusable answer review rule was created for future tasks.

## Key Learnings

- Multilayer Perceptron architecture.
- Neural network training and optimization.
- Impact of learning rates on training performance.
- Interpretation of loss curves and convergence warnings.
- Reusing fitted preprocessing pipelines.
- Preventing data leakage during model evaluation.
- Accuracy and Macro-F1 evaluation metrics.
- Fair model comparison using identical test records.
- Prediction probabilities and disagreement analysis.
- Prompt engineering and context construction.
- Evidence-grounded answers and source citations.
- Abstention when sufficient evidence is unavailable.
- Importance of factual verification in Generative AI.

## Generated Outputs

- `neural.joblib`
- `paired_predictions.csv`
- `cards.csv`
- `prompts.csv`
- `chosen_prompt.txt`
- `review_rule.md`

## Completion Status

- [x] Task 1 – Neural network training
- [x] Task 2 – Paired prediction analysis
- [x] Task 3 – Prompt experimentation
- [x] Task 4 – Evidence review
- [x] Notebook restart and complete execution

## Conclusion

Day 4 provided practical experience in deep learning and
evidence-based answer review. The neural network achieved
better performance than the baseline model on the final
test dataset.

The Generative AI exercise demonstrated the importance of
precise instructions, source verification and avoiding
unsupported answers.
