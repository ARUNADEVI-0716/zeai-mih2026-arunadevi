# Day 2 Feature Plan

## Project Question
Can we predict the type of a document using its
numerical text characteristics?

## Prediction Time
After extracting text measurements from the document
and before assigning its document category.

## Target
Document type: Guide, Invoice or Policy.

## Independent Label Source
Document categories verified by a human reviewer
against the original documents.

## Candidate Features

| Feature | Source | Unit | Coverage |
|---|---|---|---|
| words | Document text extraction | Words per document | 12/12 |
| lines | Document text extraction | Lines per document | 12/12 |

Both features are available before prediction.

## Missing-Value Rule
If a numerical input is missing, calculate its median
using only the training dataset and use that value
to fill missing inputs in all dataset splits.

Two Policy documents have unresolved missing page
counts. These values remain missing until verified
against the original source.

## Rejected Field and Leakage Risk
Reject filename as an input feature because filenames
such as invoice_01 may directly reveal the target
document category and cause data leakage.

The target column must also be excluded from the
input features.

## Dataset Limitation
The dataset contains only 12 records, which is
insufficient for a reliable three-way modeling split.
The practice digits dataset can be used for Day 3.


---

# Day 3 - Machine Learning Feature Plan

## Training Source
Scikit-learn built-in handwritten digits dataset:
load_digits(n_class=2).

The dataset contains 360 samples belonging to
digit classes 0 and 1.

## Random Seed
Random state: 7

## Dataset Partitions

| Split | Class 0 | Class 1 | Total |
|---|---:|---:|---:|
| Train | 107 | 109 | 216 |
| Dev | 35 | 37 | 72 |
| Final | 36 | 36 | 72 |
| Total | 178 | 182 | 360 |

## Exact Feature Order
1. left_ink
2. right_ink

## Practice Target
Handwritten digit class: 0 or 1.

## Project Label Plan
The actual project aims to predict document type:
Guide, Invoice or Policy.

Labels will be independently verified by a human
reviewer against the original documents.

The planned project input features are words and lines,
in that order.

Filename and target columns will be excluded to
prevent data leakage.

The existing 12 document records are insufficient
for reliable model training and evaluation.
Therefore, the digits dataset is used for Day 3
machine learning practice.

## Evaluation Protocol
- Training set: Model fitting.
- Development set: Model comparison and evaluation.
- Final set: Reserved for final evaluation.
- Missing-value statistics must be learned only
  from the training set.


---

# Required Project Transfer

## Practice Dataset Details
- Dataset: Scikit-learn handwritten digits (0 and 1).
- Class order: [0, 1].
- Split unit: Individual digit sample.
- Class 0 samples: 178.
- Class 1 samples: 182.
- Feature order: left_ink, right_ink.
- Random seed: 7.

## Project Record
Each record represents one document.

## Actual Project Inputs
- words: Total word count.
- lines: Total line count.

## Intended Label
Document type: Guide, Invoice or Policy.

## Label Collection and Annotation
Collect documents from authorized document sources.

Assign labels based on document content and purpose:
- Guide: Instructions or guidance.
- Invoice: Billing or payment-related information.
- Policy: Organizational rules or policies.

An independent human reviewer should verify each
label against the original document.

## Proposed First Batch
Collect 90 labelled documents:
- Guide: 30
- Invoice: 30
- Policy: 30

This is a proposed collection target, not an
existing dataset.

## Leakage Prevention
Exclude filenames and target labels from inputs.
Keep duplicate documents and documents from the
same source group within the same partition.
Fit preprocessing only on training data.

## Proposed Project Evaluation
Create separate training, development and final
partitions while preserving source groups.

Compare a Majority Classifier and Logistic Regression
using accuracy, Macro-F1 and confusion matrices.

Use the development set for model selection.
Reserve the final set for independent evaluation.

## Observed Practice Results

| Model | Accuracy | Macro-F1 |
|---|---:|---:|
| Majority Classifier | 0.5139 | 0.3394 |
| Logistic Regression | 0.5972 | 0.5908 |

Logistic Regression outperformed the Majority
Classifier on both development metrics.

These results belong only to the digits practice
dataset and do not represent document classification
performance.

Project model evaluation remains pending until
sufficient independently verified labels are collected.
