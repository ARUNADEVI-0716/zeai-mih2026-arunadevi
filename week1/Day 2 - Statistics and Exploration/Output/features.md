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
