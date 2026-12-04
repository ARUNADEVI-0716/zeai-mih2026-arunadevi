# Day 10 – Baseline Models and Experiment Design

## Project: Space Mission Knowledge Graph

## Objective

The main objective of Day 10 was to prepare the data for relation classification and establish a baseline to compare the performance of machine learning models.

## Work Done

I continued working with the features generated on Day 8 and the dataset splits created on Day 9.

I converted the existing predictive features into numerical values so that they could be used as inputs for machine learning models. After encoding, I obtained 61 features and verified that the feature order was consistent across the training and development datasets.

I also created a majority-class reference rule that predicts `unrelated`, which is the most frequent class in the training dataset.

## Analysis and Observations

To understand how the reference rule works, I tested it using the sentence "Spacecraft carries Instrument".

Even though the actual relationship is `carries`, the reference rule predicted `unrelated`. This helped me understand that a majority-class baseline does not consider the meaning of the sentence or the relationship between entities.

I understood why we need a trained classification model that can learn from entity types, distances and surrounding text instead of simply predicting the most frequent class.

I also checked whether the encoded features were consistent and ensured that the sealed test dataset was not used during experiment preparation.

## Results

- Encoded features: 61
- Synthetic example shape: 1 × 61
- Reference prediction: unrelated
- Feature consistency: PASS
- Input checksum verification: PASS
- Sealed test protection: PASS
- All seven final Task 1 validation checks passed.

## What I Learned

- How to prepare extracted features for machine learning.
- Why baseline models are important when comparing model performance.
- How a majority-class prediction rule works and its limitations.
- Why maintaining the same feature order across datasets is necessary.
- How to prevent data leakage during experiment preparation.
- How experiment specifications and run logs help maintain reproducibility.

## Challenges Faced

I had to make sure that the encoded features remained consistent across the training and development datasets. I verified this by checking the feature order and encoded dimensions.

I also ensured that the sealed test dataset remained protected throughout the process.

## Generated Outputs

- `experiment_spec.json`
- `run_log.md`

## Conclusion

Day 10 helped me understand how to move from feature engineering to machine learning model preparation. I learned how to establish a reference baseline and prepare a consistent experiment setup for relation classification.

The completed work provides a foundation for training models and comparing their performance against the reference baseline.
