# Day 10 – Baseline Models and Experiment Design

## Project: Space Mission Knowledge Graph (P03)

## 1. Objective

The objective of Day 10 is to establish a baseline for relation classification using the features generated on Day 8 and the family-based dataset splits prepared on Day 9.

The classification task focuses on three relation labels:

- carries
- measures
- unrelated

## 2. Experiment Preparation

The previously validated feature dataset was used as the input for the experiment. The training and development datasets were prepared while keeping the sealed test dataset protected.

The predictive features were converted into numerical representations suitable for machine learning models.

## 3. Feature Encoding

The original predictive features were transformed into an encoded representation containing 61 features.

Feature order and consistency were verified to ensure that the training and development datasets followed the same input structure.

This preparation provides a consistent foundation for training and evaluating relation classification models.

## 4. Reference Prediction Rule

A majority-class prediction rule was established as the reference baseline.

The reference rule predicts the `unrelated` class regardless of the input sentence.

This baseline provides a simple benchmark against which trained classification models can be compared.

## 5. Synthetic Example Validation

A synthetic sentence was used to verify the encoding process and reference prediction behaviour.

| Parameter | Result |
|---|---|
| Input sentence | Spacecraft carries Instrument |
| Semantic relation | carries |
| Expected reference prediction | unrelated |
| Observed reference prediction | unrelated |
| Encoded shape | 1 × 61 |
| Validation status | PASS |

Although the sentence expresses a carries relationship, the reference rule predicts unrelated because it follows the majority-class strategy rather than learning semantic relationships.

## 6. Validation Results

| Validation Check | Status |
|---|---|
| Experiment specification | PASS |
| Feature order preservation | PASS |
| Reference rule preservation | PASS |
| Synthetic example validation | PASS |
| Input checksum verification | PASS |
| Run log verification | PASS |
| Sealed test protection | PASS |

All seven final Task 1 validation checks passed successfully.

## 7. Key Learnings

- Understood the importance of baseline models in machine learning experiments.
- Learned how predictive features are converted into numerical representations.
- Understood the behaviour and limitations of majority-class prediction.
- Learned why feature order must remain consistent across datasets.
- Understood the importance of protecting the test dataset from data leakage.
- Explored how experiment specifications support reproducibility.

## 8. Challenges and Observations

A majority-class baseline does not consider entity types, contextual information or semantic relationships. Therefore, it may produce incorrect predictions even when the relationship is clearly expressed in the input sentence.

This limitation highlights the need for trained classification models that can learn meaningful patterns from the available features.

## 9. Generated Outputs

- `experiment_spec.json`
- `run_log.md`

## 10. Limitations

- The available dataset contains a limited number of mission families.
- The relation classification task currently focuses on three classes.
- The reference rule does not learn contextual or semantic information.
- Trained model performance has not been included in this analysis.

## 11. Conclusion

Day 10 established a reproducible experiment foundation for relation classification. Feature encoding, reference prediction and experiment validation were completed successfully.

The prepared experiment provides a foundation for subsequent model training, performance comparison and relation classification evaluation.
