# Day 3 - Machine Learning and Evaluation

## What I learned today

### 1. Dataset Splitting

- Learned why a dataset should be divided into training,
  development and final sets.
- Training set is used to train the model.
- Development set is used to compare models.
- Final set is reserved for final evaluation.
- Used stratified splitting to maintain class distribution.

Dataset used: Handwritten digits (0 and 1)

| Split | Class 0 | Class 1 | Total |
|---|---:|---:|---:|
| Train | 107 | 109 | 216 |
| Dev | 35 | 37 | 72 |
| Final | 36 | 36 | 72 |

Random state: 7

### 2. Model Training

Worked with two classifiers:

- Majority Classifier: Predicts the most frequent class.
- Logistic Regression: Learns from the input features
  to predict the class.

Features used:
- left_ink
- right_ink

Also learned how SimpleImputer, StandardScaler and
Logistic Regression work together in a pipeline.

Preprocessing should be fitted only on training data
to avoid data leakage.

### 3. Model Evaluation

Learned about accuracy, Macro-F1 and confusion matrix.

Results obtained:

| Model | Accuracy | Macro-F1 |
|---|---:|---:|
| Majority Classifier | 51.39% | 0.3394 |
| Logistic Regression | 59.72% | 0.5908 |

Logistic Regression performed better than the Majority
Classifier.

Confusion matrix:

| Actual / Predicted | 0 | 1 |
|---|---:|---:|
| 0 | 26 | 9 |
| 1 | 20 | 17 |

Correct predictions: 43
Incorrect predictions: 29

### 4. Error Analysis

Checked an incorrect prediction:

- Sample ID: 214
- Actual class: 1
- Predicted class: 0
- left_ink: 169
- right_ink: 138

I noticed that both feature values were closer to
the training averages of class 0.

This could be why the model predicted class 0
instead of class 1.

Using only two features may not be sufficient
to capture the complete shape of a digit.

### 5. Saving and Reloading the Model

- Learned how to save a trained model using joblib.
- Reloaded the saved model without training it again.
- Verified predictions for three sample IDs.
- All three predictions matched.
- Preserved the 72 final sample IDs for Day 4.

### 6. Errors Faced

- ModuleNotFoundError: joblib was not installed.
  Resolved by installing the required packages.

- NameError: out was not defined after restarting
  the kernel. Resolved by running the setup cell first.

### 7. Applying to the Project

For the document classification project:

- Input features: words and lines.
- Target: Guide, Invoice or Policy.
- Labels should be verified by a human reviewer.
- Filename should not be used as an input because
  it may reveal the document category.

Currently, there are only 12 document records.
More labelled documents are needed for reliable
training and evaluation.

The scores obtained today are from the practice
digits dataset, not the actual project dataset.

## Completion Status

- [x] Dataset preparation
- [x] Model training
- [x] Model evaluation
- [x] Error analysis
- [x] Model saving and reloading
- [x] Required project transfer
- [x] Restart kernel and run all cells
- [x] Output files generated
- [x] Submission ZIP created
- [x] Task implementation updated in GitHub
