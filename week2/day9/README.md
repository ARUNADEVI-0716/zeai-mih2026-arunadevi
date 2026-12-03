# Day 9 - Graph Data Splits and Search Indexes

## Project: P03 - Space Mission Knowledge Graph

### Objective

The objective of Day 9 was to prepare mission-grouped dataset
partitions and searchable fact sentences for relation extraction
and evidence retrieval. The work focused on preventing data
leakage, comparing retrieval methods and ensuring reproducibility.

## Task 1 - Mission-Family Splits

### Implementation

- Reviewed the Day 8 feature dataset and evidence map.
- Verified the fingerprints of the previous day's outputs.
- Assigned related mission records to the same partition.
- Created separate training, development and sealed test sets.
- Prepared direct, two-hop and unsupported development queries.
- Prepared 12 private sealed evaluation questions.
- Verified mission-family, sentence and source separation.
- Recorded class distributions and absent relation classes.

### Partition Results

| Partition | Mission Families | Cards | Candidate Pairs |
|---|---|---:|---:|
| Training | JWST, Hubble, Perseverance | 24 | 73 |
| Development | Chandrayaan-3 | 8 | 26 |
| Sealed Test | Aditya-L1 | 8 | 21 |
| Total | 5 families | 40 | 120 |

### Relation Distribution

| Partition | Carries | Measures | Unrelated |
|---|---:|---:|---:|
| Training | 15 | 28 | 30 |
| Development | 6 | 9 | 11 |
| Sealed Test | 0 | 12 | 9 |

The sealed partition contains no carries examples. Mission-family
separation was preserved instead of artificially balancing classes.

### Outputs

- split_ids.csv
- dev_queries.csv
- Sealed/test_queries.csv (private local file)

**Status: Implementation completed**

## Task 2 - Fact-Sentence Retrieval

### Implementation

- Prepared a searchable corpus containing 40 fact sentences.
- Built a lexical search index using TF-IDF.
- Fitted the lexical vocabulary using training sentences only.
- Generated sentence embeddings using all-MiniLM-L6-v2.
- Excluded gold relation labels from indexed text.
- Created aligned evidence-ID manifests for both indexes.
- Saved separate model training and development partitions.
- Developed a reusable build_search_indexes.py module.
- Recorded dependency versions and index fingerprints.
- Verified saved index loading and independent rebuilding.

### Results

| Metric | Result |
|---|---|
| Indexed sentences | 40 |
| Lexical matrix shape | 40 x 513 |
| Dense matrix shape | 40 x 384 |
| Lexical non-zero values | 845 |
| Zero vectors | 0 |
| Evidence alignment | PASS |
| Model split isolation | PASS |
| Saved index reload | PASS |
| Independent rebuild checks | 7/7 PASS |
| Maximum dense embedding difference | 0.0 |

### Outputs

- indexes/lexical_vectorizer.joblib
- indexes/lexical_matrix.npz
- indexes/dense_embeddings.npy
- indexes/fact_sentences.csv
- indexes/lexical_source_manifest.csv
- indexes/dense_source_manifest.csv
- indexes/index_metadata.json
- indexes/index_checksums.json
- model_train.csv
- model_dev.csv
- src/build_search_indexes.py

**Status: Completed**

## Task 3 - Graph Leakage and Retrieval Evaluation

### Implementation

- Inspected held-out candidate pair P013.
- Selected seven predictive relation features.
- Excluded gold relation labels and identifiers from model inputs.
- Verified isolation between model partitions.
- Generated top-three rankings using both retrieval methods.
- Evaluated eight answerable development queries.
- Reviewed retrieval near misses and two-hop evidence coverage.
- Inspected the feature-generation source code.
- Rebuilt features after removing gold relation labels.

### Retrieval Results

| Metric | Lexical | Dense |
|---|---:|---:|
| Hit@1 | 37.5% | 75.0% |
| Hit@3 | 62.5% | 100.0% |
| MRR@3 | 0.5000 | 0.8333 |
| Conditional two-hop coverage | 25.0% | 75.0% |

A total of 72 ranking records were generated for 12 development
queries using two retrieval methods and three results per method.

### Near-Miss Findings

- DEV001 had lexical vocabulary coverage of 18.18%.
- ChaSTE was absent from the training vocabulary.
- DEV007 dense retrieval recovered partial evidence but did not
  support the complete two-hop relationship chain.

### Validation Results

| Validation | Result |
|---|---|
| Model input isolation | 10/10 PASS |
| Index isolation | 6/6 PASS |
| Ranking validation | 7/7 PASS |
| Feature-to-pair alignment | 6/6 PASS |
| Gold-label removal experiment | 120/120 identical |
| Output structure validation | 7/7 PASS |

### Outputs

- dev_rankings.csv
- dev_retrieval_evaluation.csv
- dev_retrieval_summary.csv
- dev_two_hop_review.csv
- dev_two_hop_summary.csv
- near_miss_analysis.md
- graph_leakage_audit.json

**Status: Retrieval implementation and available leakage checks completed**

Predicted-graph verification remains pending until the baseline
relation extraction stage.

## Task 4 - Sealed Judgments and Final Manifest

### Implementation

- Verified the SHA-256 checksum of the sealed evaluation file.
- Validated sealed question structure and evidence membership.
- Verified alignment of the sealed model partition.
- Added Git ignore rules for private evaluation files.
- Verified checksums and sizes of seven index files.
- Recorded fingerprints for 13 frozen artifacts.
- Created the sealed evaluation manifest.
- Created the primary deliverable split_index.json.
- Independently reconstructed mission-family partitions.
- Rebuilt and compared lexical and dense search indexes.

### Validation Results

| Validation | Result |
|---|---|
| Required input files | 16/16 PASS |
| Index manifest checks | 10/10 PASS |
| Frozen model partition checks | 8/8 PASS |
| Index file integrity | 7/7 PASS |
| Sealed structural checks | 9/9 PASS |
| Sealed question count | 12 |
| Sealed model records | 21 |
| Tracked sealed files | 0 |
| Final manifest checks | 11/11 PASS |
| Frozen artifact fingerprints | 13/13 PASS |
| Reconstructed partition records | 120/120 identical |
| Class distribution checks | 9/9 PASS |
| Final index reproducibility | 7/7 PASS |
| Maximum dense embedding difference | 0.0 |

### Outputs

- split_index.json
- sealed_manifest.json
- Updated day_09_run_log.md
- Updated .gitignore

**Status: Implementation and automated validation completed**

Private sealed semantic review remains unconfirmed.

## Tools and Technologies Used

- Python 3.11.9
- JupyterLab
- Pandas
- NumPy
- Scikit-learn
- TF-IDF
- Sentence Transformers
- all-MiniLM-L6-v2
- PyTorch CPU
- SciPy
- Joblib
- Hashlib
- JSON and CSV
- Git and GitHub

## Final Results

| Metric | Result |
|---|---|
| Task implementations completed | 4/4 |
| Mission families | 5 |
| Source cards | 40 |
| Candidate pairs | 120 |
| Development queries | 12 |
| Sealed queries | 12 |
| Retrieval methods | 2 |
| Ranking records | 72 |
| Dense Hit@3 | 100% |
| Frozen artifact verification | 13/13 PASS |
| Final index reproducibility | 7/7 PASS |

## Current Limitations

- The sealed partition contains no carries examples.
- Complete sealed two-hop evaluation is unavailable.
- Private sealed semantic review remains unconfirmed.
- Predicted-graph leakage verification remains pending.
- Upstream annotation independence is not fully verified.
- Original candidate-pair data contains held-out annotations.
- Training-only TF-IDF may miss unseen mission-specific terms.
- Retrieval hits do not guarantee complete answer correctness.
- Unsupported-query rejection has not yet been evaluated.
- The pretrained embedding model revision is not pinned.
- Reproducibility was verified in the current environment.

## Conclusion

Day 9 established reproducible mission-family partitions and
source-linked search indexes for the Space Mission Knowledge
Graph project. The retrieval comparison demonstrated the
advantages of meaning-based search on the current development
queries.

The frozen dataset and evaluation manifests provide a foundation
for Day 10 baseline relation extraction.

**Implementation Status: Completed with documented pending reviews**
