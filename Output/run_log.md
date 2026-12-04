# Day 10 Project Run Log

Project ID: P03

Project: Space Mission Knowledge Graph

Topic: Baseline Relation Extraction

## Environment

- Python: 3.11.9
- NumPy: 2.4.6
- Pandas: 3.1.1
- Environment: Existing Day 1 virtual environment
- Execution: Practice/workbook.ipynb

## Input files

- Day 8 pair_features.csv
- Day 8 feature_dictionary.csv
- Day 9 split_index.json
- Day 9 split_ids.csv
- Day 9 model_train.csv
- Day 9 model_dev.csv

Input revisions are tracked using SHA-256 checksums
in experiment_spec.json.

## Task 1 - Pair Features

### Topic learned

Entity-order encoding and surrounding-word features
represent candidate relationships numerically.

### Target

Relation classes: carries, measures, unrelated.

### Frozen split

- Training: 73 pairs, F02/F03/F04
- Development: 26 pairs, F01
- Sealed test: 21 pairs, F05

### Reference rule

Predict the training majority class for every pair.

Training class counts:

- carries: 15
- measures: 28
- unrelated: 30

Reference prediction: unrelated.

### Feature preparation

- One-hot categorical encoding
- Standardized numerical distances
- Binary entity-order indicator
- Binary bag-of-words with 50 training words

All fitted preprocessing uses training data only.

### Ordered features

1. `subject_type=Instrument`
2. `subject_type=Observable`
3. `subject_type=Spacecraft`
4. `object_type=Instrument`
5. `object_type=Observable`
6. `object_type=Spacecraft`
7. `entity_order=object_before_subject`
8. `entity_order=subject_before_object`
9. `character_distance`
10. `lexical_distance`
11. `subject_before_object`
12. `word=the`
13. `word=and`
14. `word=a`
15. `word=in`
16. `word=it`
17. `word=of`
18. `word=to`
19. `word=field`
20. `word=is`
21. `word=on`
22. `word=can`
23. `word=imagery`
24. `word=s`
25. `word=wide`
26. `word=also`
27. `word=including`
28. `word=that`
29. `word=with`
30. `word=camera`
31. `word=designed`
32. `word=for`
33. `word=imaging`
34. `word=primarily`
35. `word=provides`
36. `word=at`
37. `word=capture`
38. `word=function`
39. `word=like`
40. `word=makes`
41. `word=measurements`
42. `word=spectrograph`
43. `word=visible`
44. `word=weather`
45. `word=chemical`
46. `word=direction`
47. `word=gathers`
48. `word=has`
49. `word=scientists`
50. `word=spectra`
51. `word=ultraviolet`
52. `word=was`
53. `word=as`
54. `word=be`
55. `word=by`
56. `word=could`
57. `word=examines`
58. `word=identify`
59. `word=images`
60. `word=instrument`
61. `word=instruments`

### Evaluation plan

Compare the majority reference and NumPy linear
classifier on the same 26 development IDs.

Report macro-F1 and complete directed triple matches.
Record retrieval hit@3 for the baseline handoff.

The sealed test will not be evaluated.

### Tiny example

Synthetic sentence: Spacecraft carries Instrument.

Semantic relation: carries.
Expected majority reference: unrelated.
Observed majority reference: unrelated.

Result: PASS.

### Observed results

- Training matrix: 73 x 61
- Development matrix: 26 x 61
- Missing feature values: 0
- Duplicate pair IDs: 0
- Family leakage: None detected
- Deterministic encoding: PASS

### Saved artifacts

- experiment_spec.json
- run_log.md

Task 1 status: PASS.

## Task 2 - Relation Scores
Implemented a NumPy multiclass linear classifier
using matrix multiplication, softmax, cross-entropy
loss and gradient descent.

Model settings: {'n_classes': 3, 'learning_rate': 0.05, 'epochs': 1000, 'l2': 0.001, 'seed': 7}

Training input: (73, 61)
Development input: (26, 61)

Initial loss: 1.099260
Final loss: 0.112882

Development predictions: 26
Predicted graph edges: 18

Prediction files:
- baseline_predictions.csv
- reference_predictions.csv
- linear_predictions.csv

Primary graph artifact:
- baseline_edges.csv

Supporting code:
- baseline_model.py

Reproducible run:
Open Practice/workbook.ipynb using the existing
Day 1 environment and run Tasks 1 and 2 in order.

Sealed test: Not evaluated.

Task 2 status: PASS.

## Task 3 - Triple Accuracy
Evaluated both models on the same 26 development
candidate pairs.

Metrics:
             model                  metric     value  evaluated_count class_or_k development_split            run_id
majority_reference                accuracy  0.423077               26        all               dev P03_D10_linear_v1
majority_reference                macro_f1  0.198198               26        all               dev P03_D10_linear_v1
      numpy_linear                accuracy  0.884615               26        all               dev P03_D10_linear_v1
      numpy_linear                macro_f1  0.899749               26        all               dev P03_D10_linear_v1
majority_reference complete_triple_matches  0.000000               11        all               dev P03_D10_linear_v1
majority_reference               triple_f1  0.000000               11        all               dev P03_D10_linear_v1
      numpy_linear complete_triple_matches 11.000000               11        all               dev P03_D10_linear_v1
      numpy_linear               triple_f1  0.880000               11        all               dev P03_D10_linear_v1

Graph evaluation:
             model  gold_triples  predicted_triples  complete_matches  false_positive  false_negative  triple_precision  triple_recall  triple_f1
majority_reference            11                  0                 0               0              11          0.000000            0.0       0.00
      numpy_linear            11                 14                11               3               0          0.785714            1.0       0.88

Classification errors: 3
Misdirected edges: 0
Unrelated errors: 3

Inspected source-linked development examples.

Limitation:
Binary bag-of-words discards word order and the linear classifier cannot directly learn nonlinear interactions between entity types and contextual words. On Day 11, test a small neural classifier using the same features and frozen splits.

Artifacts:
- metrics.csv
- error_review.md
- triple_results.csv
- development_errors.csv
- confusion_matrix.csv
- confusion_matrix.png

Sealed test: Not evaluated.

Task 3 status: PASS.

## Task 4 - Baseline Handoff
Saved trained weights, fitted preprocessing,
ordered features and model configuration.

Three replay IDs:
['P001', 'P002', 'P003']

Three prediction reload checks: PASS.
All 26 development predictions: PASS.

Retrieval hit@3: 1.0
Graph version: baseline_v1
Predicted graph edges: 18

Day 11 handoff:
- day11_handoff.json
- day11_handoff.md

Sealed test: Not evaluated.

Task 4 status: PASS.
