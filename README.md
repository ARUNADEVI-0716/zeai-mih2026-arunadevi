# Space Mission Knowledge Graph

## Project Objective

Build a source-backed knowledge graph that answers questions
about what a spacecraft carries and what an instrument measures,
with traceable evidence for each relationship.

## Current Implementation

### Day 6 - Graph Scope and Relation Labels

- Defined graph schema and directed relationships.
- Defined two-hop graph traversal and acceptance cases.
- Prepared source inventory and project scope.

### Day 7 - Data Ingestion

- Collected data across five mission families.
- Prepared 40 source-linked fact cards.
- Annotated 120 candidate relation pairs.
- Validated data structure and source attribution.
- Developed a reusable parser and reproducibility checks.

### Day 8 - Features and Evidence Preparation

- Created an alias dictionary for entity names and abbreviations.
- Identified contextual entity mentions in source sentences.
- Extracted entity positions and verified evidence offsets.
- Generated features for all 120 candidate relation pairs.
- Prepared entity types, entity order, character distance,
  lexical distance and intervening text features.
- Created a source-linked evidence map.
- Recorded feature definitions and dataset fingerprints.

### Day 9 - Graph Data Splits and Search Indexes

- Created mission-family-based training, development and
  sealed test partitions.
- Prepared 12 development queries and 12 sealed test queries.
- Built a TF-IDF lexical search index.
- Built a dense search index using all-MiniLM-L6-v2.
- Excluded gold relation labels from indexed text.
- Generated aligned source-ID manifests for both indexes.
- Evaluated top-three retrieval results and two-hop evidence.
- Reviewed retrieval near misses and potential data leakage.
- Verified feature independence by removing gold relation
  labels and rebuilding all 120 feature rows.
- Protected sealed evaluation files using Git ignore rules.
- Created split_index.json and sealed_manifest.json.
- Independently reproduced dataset splits and search indexes.

### Day 10 - Baseline Relation Extraction

- Reused frozen mission-family training and development splits.
- Prepared 73 training and 26 development candidate pairs.
- Implemented training-fitted categorical and numerical encoding.
- Created binary bag-of-words features using training vocabulary.
- Generated 61 encoded features for relation classification.
- Implemented a majority-class reference rule.
- Trained a NumPy-based linear relation classifier.
- Evaluated accuracy, macro F1 and relation-wise performance.
- Generated 18 source-traceable baseline graph edge records.
- Evaluated exact directed graph triples.
- Saved model weights, preprocessing and feature order.
- Verified three-ID replay and full development reproducibility.
- Prepared Day 11 handoff artifacts.

### Day 11 - Neural Relation Scoring

- Replayed the saved Day 10 linear baseline.
- Preserved the frozen dataset splits and preprocessing.
- Trained a neural MLP with architecture 61 -> 16 -> 3.
- Used the same 73 training and 26 development examples.
- Compared linear and neural models using identical development IDs.
- Generated relation-wise metrics and confusion matrices.
- Analysed prediction disagreements and shared errors.
- Saved neural model weights and training history.
- Implemented a reusable NumPy-based neural model loader.
- Reproduced all 26 development predictions without retraining.
- Generated 17 source-traceable neural graph edge records.
- Verified subject and object evidence spans.
- Evaluated exact directed graph triples.
- Prepared Day 12 handoff artifacts.

### Day 12 - Build the Second Component

- Analysed Day 11 relation prediction errors.
- Defined entity type and directed relationship validation rules.
- Implemented typed adjacency lists for both models.
- Validated source records and mission-family consistency.
- Implemented evidence-backed two-hop graph reasoning.
- Added insufficient-evidence handling for missing relationships.
- Compared component-enabled and disabled configurations.
- Evaluated 26 development relation pairs.
- Evaluated four structured two-hop development questions.
- Selected the linear model with typed graph reasoning.
- Created a reusable standalone execution script.
- Verified byte-for-byte output reproducibility.
- Documented remaining semantic errors and limitations.

### Day 13 - Integrate Project Inference

- Defined the inference input and output contract.
- Implemented required field validation and stable record IDs.
- Reused the saved linear model and training-fitted preprocessing.
- Reproduced predictions for all 26 development candidate pairs.
- Integrated model predictions with typed graph reasoning.
- Accepted 16 graph relationships and rejected two invalid relationships.
- Implemented structured two-hop inference with source passages.
- Created a standalone inference entry point.
- Tested valid inputs, missing fields and missing graph relationships.
- Recorded 21 execution trace entries across seven pipeline stages.
- Verified insufficient-evidence handling without modifying the original graph.
- Saved example inputs and expected outputs in examples.jsonl.
- Reproduced all three example responses through standalone execution.
- Recorded implementation fingerprints and execution commands.
- Verified previous artifact and sealed test integrity.

### Day 14 - Test Failure Handling

- Identified failure scenarios involving missing graph relationships
  and missing source evidence.
- Implemented an evidence guard to validate graph paths and source
  information before returning answers.
- Added safe failure handling and structured failure logging.
- Tested normal, borderline, missing-evidence, and invalid-input cases.
- Preserved valid alternative paths when other paths contained
  incomplete evidence.
- Passed all 9 controlled evaluation cases.
- Maintained evidence coverage for all 4 structured development questions.
- Recorded zero unnecessary deferrals across the 4 development questions.
- Created reusable regression cases and a standalone replay script.
- Verified deterministic regression results and sealed test integrity.

### Day 15 - Checkpoint the Working Pipeline

- Inventoried 21 fitted and supporting assets with SHA-256 fingerprints.
- Selected three representative replay records covering normal reasoning, alternative path recovery and missing-second-edge handling.
- Executed the integrated inference pipeline in a fresh Python process using saved artifacts.
- Verified all three replay records against their expected results.
- Validated all four returned source evidence records.
- Achieved 100% replay validation and 100% coverage among expected-supported records.
- Recorded overall complete two-hop coverage of 66.67% across three replay inputs, including one intentionally unsupported case.
- Confirmed deterministic replay through identical JSON outputs and SHA-256 fingerprints.
- Verified original graph preservation and fitted asset integrity.
- Verified sealed query and model partition integrity without performing sealed test evaluation.
- Froze the Week 3 implementation revision and generated the checkpoint manifest.
- Documented open limitations and prepared the Day 16 handoff.
  
## Project Structure

- src/ - Reusable implementation code
- tests/ - Automated tests
- Data/ - Input datasets
- Output/ - Project artifacts and results
- Output/indexes/ - Lexical and dense search indexes
- Output/model/ - Saved linear baseline model and preprocessing
- Output/neural_model/ - Saved neural weights and reusable loader
- Practice/ - Daily practice notebooks
- Sealed/ - Private evaluation files, maintained locally

## Setup

Python 3.11

Install the project dependencies:

    pip install -r requirements.txt

Additional retrieval dependencies, if not already installed:

    pip install sentence-transformers scikit-learn scipy joblib

The search indexes were built using CPU-based inference.
Exact environment versions are recorded in
Output/indexes/index_metadata.json.

## Run the Parser

    python src/parse_cards.py --input Data/raw_annotations.jsonl --output Output

## Rebuild Search Indexes

    python src/build_search_indexes.py --cards Output/cards.jsonl --output Verification/rebuilt_indexes

The lexical vocabulary is fitted using training sentences only.
Both indexes contain the same 40 eligible source sentences.

Gold relation labels and sealed evaluation questions are
excluded from indexed text.

## Reload Saved Relation Models

The linear baseline and neural model use the same
training-fitted preprocessing and frozen feature order.

### Linear Baseline

- Model directory: Output/model/
- Loader: Output/model/load_baseline.py
- Weights: Output/model/baseline_weights.npz

### Neural Model

- Model directory: Output/neural_model/
- Loader: Output/neural_model/load_neural.py
- Weights: Output/neural_model/neural_weights.npz

Both loaders reproduce relation predictions from saved
model artifacts without retraining.

The neural loader reuses the baseline feature transformation
and implements ReLU and softmax inference using NumPy.

## Rebuild Graph Reasoning Component

    python src/run_graph_reasoning.py

The standalone script verifies input fingerprints,
validates source records, builds typed adjacency lists,
and reproduces the two-hop graph paths.

The rebuilt component output matches the original
output byte for byte.

## Run the Integrated Inference Pipeline

```bash
python src/run_inference.py --input Output/day13_demo_input.json --output Output/day13_demo_output.json
```

The integrated pipeline loads the saved linear model, prepares features, predicts relationships, validates graph edges and performs evidence-backed two-hop reasoning.

The pipeline returns structured answers with graph paths, evidence IDs and source passages.

Missing required fields return invalid_input, while missing required graph relationships return insufficient_evidence.

## Replay Saved Inference Examples

```bash
python Output/run_day13_pipeline.py --examples Output/examples.jsonl --output Output/day13_replay_results.jsonl
```

The standalone replay script reproduces valid-input, missing-field and missing-edge scenarios using saved expected outputs.

Controlled edge removal is performed only on a temporary graph copy for validation.

All three example responses were reproduced exactly without retraining the model or modifying the original graph.

## Current Results

### Dataset Validation

| Metric | Count |
| --- | ---: |
| Raw records | 41 |
| Accepted cards | 40 |
| Rejected records | 1 |
| Duplicate records | 0 |
| Candidate relation pairs | 120 |
| Mission families | 5 |
| Source records | 13 |
| Feature records | 120 |
| Evidence map records | 120 |

All four parser output checksums matched after restructuring.

### Mission-Family Partitions

| Partition | Mission Families | Cards | Pairs |
| --- | --- | ---: | ---: |
| Training | JWST, Hubble, Perseverance | 24 | 73 |
| Development | Chandrayaan-3 | 8 | 26 |
| Sealed Test | Aditya-L1 | 8 | 21 |
| Total | 5 families | 40 | 120 |

Mission families are assigned to separate partitions to
reduce leakage between training and evaluation.

### Relation Distribution

| Partition | Carries | Measures | Unrelated |
| --- | ---: | ---: | ---: |
| Training | 15 | 28 | 30 |
| Development | 6 | 9 | 11 |
| Sealed Test | 0 | 12 | 9 |
| Total | 21 | 49 | 50 |

### Search Indexes

| Index | Method | Matrix Shape |
| --- | --- | --- |
| Lexical | TF-IDF | 40 x 513 |
| Dense | all-MiniLM-L6-v2 | 40 x 384 |

### Development Retrieval Performance

Evaluation was conducted using eight answerable development
queries. Two-hop coverage was reviewed separately using four
two-hop queries.

| Metric | Lexical | Dense |
| --- | ---: | ---: |
| Hit@1 | 37.5% | 75.0% |
| Hit@3 | 62.5% | 100.0% |
| MRR@3 | 0.5000 | 0.8333 |
| Conditional two-hop coverage | 25.0% | 75.0% |

Dense retrieval performed better on the current development
queries. However, retrieval hits alone do not establish
complete answer correctness.

### Reproducibility and Integrity

| Validation | Result |
| --- | --- |
| Mission-family isolation | PASS |
| Model partition isolation | PASS |
| Model input leakage checks | 10/10 PASS |
| Index isolation checks | 6/6 PASS |
| Ranking validation | 7/7 PASS |
| Gold-label removal experiment | 120/120 identical |
| Index file integrity | 7/7 PASS |
| Sealed structural validation | 9/9 PASS |
| Final manifest validation | 11/11 PASS |
| Frozen artifact verification | 13/13 PASS |
| Rebuilt partition assignments | 120/120 identical |
| Final index reproducibility | 7/7 PASS |
| Maximum dense embedding difference | 0.0 |

### Relation Extraction Performance

All models were evaluated using the same 26 frozen
development candidate pairs from Chandrayaan-3.

| Model | Accuracy | Macro F1 |
| --- | ---: | ---: |
| Majority-class reference | 42.31% | 19.82% |
| NumPy linear baseline | 88.46% | 89.97% |
| Neural MLP | 84.62% | 84.44% |

### Relation-wise F1 Comparison

| Relation | Linear Baseline | Neural MLP |
| --- | ---: | ---: |
| Carries | 100.00% | 83.33% |
| Measures | 85.71% | 90.00% |
| Unrelated | 84.21% | 80.00% |

The linear baseline performs better overall on the current
development split. The neural model improves measures-class
F1 but introduces a regression in carries classification.

### Neural Model Configuration

| Parameter | Value |
| --- | --- |
| Input features | 61 |
| Hidden units | 16 |
| Output classes | 3 |
| Activation | ReLU |
| Optimizer | Adam |
| Random seed | 7 |
| Training examples | 73 |
| Development examples | 26 |
| Training iterations | 288 |
| Training accuracy | 100% |
| Development accuracy | 84.62% |

### Paired Prediction Outcomes

| Outcome | Count |
| --- | ---: |
| Both models correct | 22 |
| Neural model only correct | 0 |
| Linear baseline only correct | 1 |
| Both models incorrect | 3 |
| Models agree | 24 |
| Models disagree | 2 |

### Directed Graph Evaluation

| Metric | Linear Baseline | Neural MLP |
| --- | ---: | ---: |
| Edge records | 18 | 17 |
| Unique predicted triples | 14 | 13 |
| Unique gold triples | 11 | 11 |
| True positives | 11 | 10 |
| False positives | 3 | 3 |
| False negatives | 0 | 1 |
| Precision | 78.57% | 76.92% |
| Recall | 100.00% | 90.91% |
| F1 | 88.00% | 83.33% |

Edge records retain individual evidence references.
Exact triple evaluation removes duplicate directed triples
before calculating graph precision, recall and F1.

Predicted edges are experimental model outputs and must not
be treated as independently verified facts.

### Model Reproducibility

| Validation | Result |
| --- | --- |
| Baseline three-ID replay | 3/3 PASS |
| Baseline development reload | 26/26 PASS |
| Neural three-ID replay | 3/3 PASS |
| Neural development reload | 26/26 PASS |
| Neural maximum probability difference | 0.0 |
| Neural endpoint evidence checks | 34/34 PASS |
| Neural graph validation | 19/19 PASS |
| Frozen artifact preservation | 13/13 PASS |
| Sealed test model evaluation | Not performed |

### Day 12 - Component Performance

| Metric | Linear OFF | Linear ON | Neural OFF | Neural ON |
| --- | ---: | ---: | ---: | ---: |
| Correct predictions | 23/26 | 25/26 | 22/26 | 24/26 |
| Relation accuracy | 88.46% | 96.15% | 84.62% | 92.31% |
| False-positive edges | 3 | 1 | 3 | 1 |
| Missing edges | 0 | 0 | 1 | 1 |
| Complete two-hop answers | 0/4 | 4/4 | 0/4 | 3/4 |

Both models improved by 7.69 percentage points after
enabling the second component.

### Two-Hop Graph Evaluation

| Metric | Linear | Neural |
| --- | ---: | ---: |
| Accepted edge records | 16 | 15 |
| Rejected edge records | 2 | 2 |
| Total evidence path records | 11 | 9 |
| Semantically supported paths | 10 | 8 |
| Unsupported paths | 1 | 1 |
| Supported path fraction | 90.91% | 88.89% |
| Complete answer coverage | 100% | 75% |

The selected configuration is the linear baseline with
typed graph reasoning.

The selected model achieved a macro F1 of 96.66%.

Question coverage uses all four structured development
questions as its denominator. Path support uses all
returned evidence path records as its denominator.

The disabled configuration does not perform graph joins.

### Day 12 Reproducibility

| Validation | Result |
| --- | --- |
| Input fingerprint verification | PASS |
| Component fingerprint verification | PASS |
| Independent execution | PASS |
| Rebuilt path records | 20/20 |
| Selected linear path records | 11/11 |
| Original and rebuilt output comparison | Identical |
| SHA-256 fingerprint comparison | Identical |
| Complete two-hop demonstration | PASS |
| Missing second-edge demonstration | PASS |
| Sealed test evaluation | Not performed |

### Day 13 - Integrated Inference Performance

| **Metric** | **Result** |
| --- | --- |
| Development candidate pairs | 26 |
| Encoded model features | 61 |
| Predicted edge records | 18 |
| Accepted edge records | 16 |
| Rejected edge records | 2 |
| Structured development questions | 4 |
| Complete two-hop answers | 4/4 |
| Returned evidence paths | 10 |
| Two-hop evidence coverage | 100% |
| Execution trace records | 21 |
| Execution stages per input | 7 |

The integrated inference pipeline uses the selected linear baseline with typed graph reasoning.

Two-hop evidence coverage uses all four structured development questions as its denominator, including unanswered questions.

Complete evidence-path coverage does not establish semantic answer correctness.

### Inference Scenario Validation

| **Record ID** | **Scenario** | **Output Status** | **Result** |
| --- | --- | --- | --- |
| TRACE001 | Valid input | supported_candidate | PASS |
| TRACE002 | Missing required field | invalid_input | PASS |
| TRACE003 | Missing second graph edge | insufficient_evidence | PASS |

The valid-input scenario returned ChaSTE with both supporting source passages.

The missing-field scenario was rejected before model inference.

The missing-edge scenario returned insufficient evidence without modifying the original graph.

### Day 13 Reproducibility

| **Validation** | **Result** |
| --- | --- |
| Saved model prediction replay | 26/26 PASS |
| Saved edge reproduction | 18/18 PASS |
| Execution trace completeness | 21/21 PASS |
| Stable record ID validation | PASS |
| Output contract validation | PASS |
| Original graph preservation | PASS |
| Missing-field CLI validation | PASS |
| Notebook example replay | 3/3 PASS |
| Standalone example replay | 3/3 PASS |
| Exact output reproduction | 3/3 PASS |
| Implementation fingerprints recorded | 6 |
| Previous artifact integrity | 4/4 PASS |
| Sealed query fingerprint | PASS |
| Sealed model partition fingerprint | PASS |
| External sealed data isolation | PASS |
| Sealed test evaluation | Not performed |

## Day 14 - Failure Handling Regression

Run the regression replay:

    python Output/run_day14_regression.py

### Validation Results

| Metric | Result |
|---|---|
| Controlled evaluation | 9/9 PASS |
| Regression replay | 9/9 PASS |
| Structured development evidence coverage | 4/4 (100%) |
| Unnecessary development deferrals | 0/4 |
| Unsafe acceptances in controlled cases | 0 |
| Deterministic replay | PASS |
| Sealed query integrity | PASS |
| Sealed model partition integrity | PASS |
| Sealed test evaluation | Not performed |

### Known Limitations

- The known P104 semantic false positive remains unresolved.
- Evidence validation confirms evidence availability and completeness,
  but does not guarantee semantic correctness.
- Sealed test semantic review remains pending.

## Key Project Artifacts

| Artifact | Purpose |
| --- | --- |
| Output/graph_schema.md | Graph schema and relation definitions |
| Output/cards.jsonl | Source-linked fact sentences |
| Output/candidate_pairs.csv | Annotated relation candidates |
| Output/alias_dictionary.csv | Entity aliases and abbreviations |
| Output/pair_features.csv | Relation extraction features |
| Output/evidence_map.csv | Source-linked entity evidence |
| Output/feature_snapshot.json | Feature dataset fingerprints |
| Output/split_ids.csv | Frozen mission-family assignments |
| Output/dev_queries.csv | Development evaluation questions |
| Output/dev_rankings.csv | Top-three retrieval rankings |
| Output/graph_leakage_audit.json | Leakage audit findings |
| Output/sealed_manifest.json | Sealed evaluation metadata |
| Output/split_index.json | Primary Day 9 deliverable |
| Output/day8_run_log.md | Day 8 implementation log |
| Output/day_09_run_log.md | Day 9 implementation log |
| Output/model_train.csv | Frozen model training partition |
| Output/model_dev.csv | Frozen model development partition |
| Output/experiment_spec.json | Baseline experiment specification |
| Output/metrics.csv | Baseline evaluation metrics |
| Output/linear_predictions.csv | Linear development predictions |
| Output/model/baseline_weights.npz | Saved linear model weights |
| Output/model/preprocessing.json | Training-fitted preprocessing |
| Output/model/load_baseline.py | Reusable baseline model loader |
| Output/baseline_edges.csv | Primary Day 10 deliverable |
| Output/day11_handoff.json | Day 10 to Day 11 handoff |
| Output/day11_baseline_replay.csv | Baseline replay verification |
| Output/neural_model/neural_weights.npz | Saved neural model weights |
| Output/neural_model/preprocessing.json | Preserved preprocessing |
| Output/neural_model/config.json | Neural model configuration |
| Output/neural_model/load_neural.py | Reusable neural model loader |
| Output/neural_predictions.csv | Neural development predictions |
| Output/neural_scores.csv | Neural evaluation metrics |
| Output/neural_training_history.csv | Neural training loss history |
| Output/paired_predictions.csv | Aligned model predictions |
| Output/model_comparison.csv | Overall model comparison |
| Output/relation_comparison.csv | Relation-wise comparison |
| Output/neural_error_analysis.csv | Analysed prediction errors |
| Output/graph_comparison.csv | Exact directed triple evaluation |
| Output/neural_edge_traceability.csv | Subject and object evidence verification |
| Output/day11_neural_replay.csv | Neural model replay verification |
| Output/neural_edges.csv | Primary Day 11 deliverable |
| Output/day11_run_log.md | Day 11 implementation log |
| Output/day12_handoff.json | Day 11 to Day 12 handoff |
| Output/day12_handoff.md | Human-readable project handoff |
| src/inference_contract.py | Reusable input and output contract |
| src/run_inference.py | Integrated inference entry point |
| Output/day13_inference_contract.json | Inference contract specification |
| Output/day13_input_validation.csv | Input validation results |
| Output/day13_task1_summary.json | Input contract validation summary |
| Output/day13_demo_input.json | Example inference input |
| Output/day13_demo_output.json | Evidence-backed inference response |
| Output/day13_dev_inference_summary.csv | Development inference results |
| Output/day13_task2_summary.json | Pipeline integration summary |
| Output/day13_trace_inputs.jsonl | Execution trace inputs |
| Output/day13_trace_responses.jsonl | Execution trace responses |
| Output/day13_execution_trace.csv | Pipeline execution trace records |
| Output/day13_missing_field_input.json | Missing-field validation input |
| Output/day13_missing_field_output.json | Missing-field CLI response |
| Output/day13_trace_validation.csv | Inference scenario validation |
| Output/day13_task3_summary.json | Execution tracing summary |
| Output/examples.jsonl | Primary Day 13 example deliverable |
| Output/run_day13_pipeline.py | Standalone inference replay script |
| Output/day13_replay_results.jsonl | Independent replay results |
| Output/day13_replay_validation.csv | Exact output comparison |
| Output/day13_reproducibility_manifest.json | Implementation fingerprints and run commands |
| Output/day13_task4_summary.json | Final reproducibility summary |
| Output/day13_run_log.md | Day 13 implementation log |
| Output/day14_failure_spec.json | Selected failure scenarios and expected behaviour |
| Output/day14_task1_summary.json | Failure identification results |
| Output/day14_failure_log.csv | Structured failure records and reasons |
| Output/day14_task2_summary.json | Evidence guard implementation results |
| Output/day14_controlled_evaluation.csv | Controlled failure evaluation results |
| Output/day14_dev_evaluation.csv | Development evaluation results |
| Output/day14_dev_responses.jsonl | Development inference responses |
| Output/day14_task3_summary.json | Failure handling evaluation summary |
| Output/day14_decision_rule.json | Evidence validation and response decision rules |
| Output/regression_cases.csv | Nine reusable regression test cases |
| Output/run_day14_regression.py | Standalone regression replay script |
| Output/day14_regression_results.jsonl | Regression replay results |
| Output/day14_handoff.json | Reproducibility and implementation handoff |
| Output/day14_run_log.md | Day 14 implementation and validation log |
| Output/run_day15_replay.py | Reusable fresh-process replay runner |
| Output/day15_asset_inventory.csv | Fitted and supporting asset inventory |
| Output/day15_replay_inputs.jsonl | Representative replay inputs |
| Output/day15_replay_outputs.jsonl | Fresh-process replay responses |
| Output/day15_replay_comparison.csv | Expected and observed output comparison |
| Output/day15_replay_metrics.json | Controlled replay evaluation metrics |
| Output/day15_reproducibility.json | Deterministic replay verification |
| Output/day15_checkpoint_inventory.csv | Frozen checkpoint artifact inventory |
| Output/day15_sealed_integrity.json | Sealed test integrity verification |
| Output/day15_open_limitations.csv | Remaining project limitations |
| Output/week3_manifest.md | Week 3 checkpoint manifest |
| Output/day15_handoff.json | Day 16 handoff |
| Output/day15_final_run_log.md | Completed Day 15 execution log |
| Practice/day15_workbook.ipynb | Day 15 practice workbook |

## Sealed Evaluation

The sealed evaluation contains 12 questions and 21 candidate
relation pairs from the held-out Aditya-L1 mission family.

Private evaluation files are maintained outside the working
repository. Their revision, counts and SHA-256 fingerprints
are recorded in the sealed manifest.

Sealed questions and judgments must not be used for training,
retrieval tuning or prompt construction.

Day 13 verification confirmed that the original sealed query and model partition SHA-256 fingerprints remain unchanged.

The sealed files remain outside the working repository and were not used for inference evaluation or model tuning.

## Limitations

- The sealed partition contains no carries examples.
- Complete sealed two-hop evaluation is unavailable.
- Private sealed semantic review remains unconfirmed.
- Predicted-graph leakage verification remains pending.
- Upstream annotation independence is not fully verified.
- Original candidate-pair data contains held-out annotations.
- Training-only TF-IDF may miss unseen mission-specific terms.
- Missing-field and missing-edge rejection have been validated, but general unsupported natural language query rejection remains unevaluated.
- The pretrained embedding model revision is not pinned.
- Reproducibility has been verified in the current environment.
- Full notebook reruns and detailed raw-source verification
  remain pending.

- Relation models were trained using only 73 candidate pairs.
- Development evaluation covers a single mission family.
- Binary bag-of-words features discard word order.
- The neural model shows possible overfitting.
- The neural model does not outperform the linear baseline overall.
- High prediction confidence does not guarantee correctness.
- Multi-instrument sentences can cause relation association errors.
- Predicted graph edges require semantic review.
- Sealed test model performance remains unknown.


- Typed validation cannot identify all semantic errors.
- P104 remains an incorrect ChaSTE-to-seismicity relationship.
- The neural model misses the Vikram-to-ILSA relationship.
- Source traceability does not guarantee semantic correctness.
- Two-hop evaluation uses manually structured query inputs.
- Observable targets are specified before graph traversal.
- Only four two-hop development questions were evaluated.
- The results do not establish end-to-end natural language QA accuracy.

- The integrated inference pipeline requires structured entity IDs.
- Natural language entity mapping is not automated.
- Controlled graph-edge removal is used only for reproducibility testing.
- Exact replay validation is limited to three saved inference scenarios.
- Complete two-hop evidence coverage does not guarantee semantic answer correctness.

## Next Stage

Day 14 - Continue Project Implementation

- Review the official Day 14 project brief and workbook.
- Continue using the validated Day 13 inference pipeline.
- Reuse the selected linear model with typed graph reasoning.
- Preserve frozen dataset splits and implementation fingerprints.
- Retain saved example records for regression testing.
- Review remaining semantic relationship errors.
- Maintain source traceability and insufficient-evidence handling.
- Evaluate sealed data only when explicitly authorized.

The linear model with typed graph reasoning remains the selected configuration based on development evidence.

The integrated inference pipeline has been validated through standalone execution and exact example replay.
