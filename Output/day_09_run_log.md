# Day 9 - Task 1: Mission-family splits

## Input version
Day 8 - 0eda8ac

## Split counts
- Train: 3 families, 24 cards, 73 pairs
- Development: 1 family, 8 cards, 26 pairs
- Sealed test: 1 family, 8 cards, 21 pairs

## Relation distribution
Split       Carries  Measures  Unrelated
Train       15       28        30
Development 6        9         11
Sealed      0        12        9

## Evaluation queries
- Development: 12 queries
- Sealed: 12 queries
- Each set: 8 supported and 4 unsupported

## Validation
- Input fingerprint verification: PASS
- Mission-family separation: PASS
- Sentence separation: PASS
- Source separation: PASS
- Query uniqueness: PASS

## Sealed checksum
SHA256:
031EFEE06B137B1366351CBE59748F0734E37695EAA6C004D53EFF423A4033D0

## Limitations
The sealed split has no annotated carries relations.
Sealed queries currently cover direct relations only.
Final semantic and evidence review remains pending.
Sealed judgments are kept outside the working repository.


## Task 2 - Meaning-based Retrieval

### Implementation
- Prepared 40 original fact sentences.
- Created disjoint train, development and sealed model splits.
- Built TF-IDF lexical search index.
- Fitted TF-IDF vocabulary using training sentences only.
- Built dense search index using all-MiniLM-L6-v2.
- Excluded gold relation annotations from indexed text.
- Generated aligned source-ID manifests.
- Created reusable build_search_indexes.py script.
- Recorded dependency versions and output checksums.

### Results
- Lexical matrix: 40 x 513
- Dense matrix: 40 x 384
- Lexical non-zero values: 845
- Zero vectors: 0
- Training pairs: 73
- Development pairs: 26
- Sealed pairs: 21
- Evidence ID alignment: PASS
- Model split isolation: PASS
- Saved index reload: PASS
- Independent rebuild: PASS
- Reproducibility checks: 7/7 PASS
- Maximum dense embedding difference: 0.0
- Fingerprinted index files: 7

### Limitations
- Training-only TF-IDF may ignore unseen mission-specific terms.
- Pretrained embedding model revision is not pinned.
- Reproducibility verified in the current environment.
- Original candidate-pair data contains held-out annotations;
  these must remain excluded from model fitting and predicted graphs.
- Sealed judgments remain outside the repository.

### Status
Task 2 implementation and validation completed.


## Task 3 - Graph Leakage and Retrieval Evaluation

### Implementation
- Inspected held-out development pair P013.
- Prepared seven model input features.
- Excluded gold relation labels and identifiers from model inputs.
- Verified train, development and sealed split isolation.
- Generated lexical and dense top-three retrieval rankings.
- Evaluated eight answerable development queries.
- Reviewed retrieval near misses and two-hop evidence coverage.
- Inspected the feature-generation source code.
- Rebuilt features after removing gold relation labels.

### Retrieval Results
- Total development queries: 12
- Total ranking rows: 72
- Lexical Hit@1: 37.5%
- Dense Hit@1: 75%
- Lexical Hit@3: 62.5%
- Dense Hit@3: 100%
- Lexical MRR@3: 0.5000
- Dense MRR@3: 0.8333
- Lexical two-hop coverage: 25%
- Dense two-hop coverage: 75%

### Near-Miss Findings
- DEV001 lexical vocabulary coverage: 18.18%.
- ChaSTE was absent from the training vocabulary.
- DEV007 dense retrieval recovered partial evidence
  but failed to support the complete relationship chain.

### Validation
- Model-input isolation: 10/10 PASS
- Index isolation: 6/6 PASS
- Ranking validation: 7/7 PASS
- Feature-to-pair alignment: 6/6 PASS
- Gold-label removal experiment: PASS
- All 120 rebuilt feature rows matched original values.
- Output structure validation: 7/7 PASS

### Limitations
- Predicted graph audit remains pending.
- Upstream annotation independence is not fully verified.
- Two-hop coverage depends on validated mission-context mappings.
- Hit@3 does not establish answer correctness.
- Unsupported-query rejection has not been evaluated.
- Sealed queries were not used for retrieval tuning.

### Status
Retrieval implementation and available leakage checks completed.
Predicted graph verification remains pending.


## Task 4 - Sealed Judgments and Final Manifest

### Implementation
- Froze mission-grouped dataset partitions.
- Verified the SHA-256 checksum of the sealed evaluation key.
- Validated 12 sealed questions without exposing their contents.
- Verified alignment of 21 sealed model records.
- Added Git ignore rules to protect sealed evaluation files.
- Verified checksums and sizes of all seven index files.
- Recorded fingerprints for 13 frozen artifacts.
- Created sealed_manifest.json.
- Created the primary deliverable split_index.json.
- Independently reconstructed dataset partitions.
- Rebuilt and compared both search indexes.

### Validation Results
- Required input files: 16/16 PASS
- Index manifest checks: 10/10 PASS
- Frozen model partition checks: 8/8 PASS
- Index checksum and size checks: 7/7 PASS
- Sealed structural checks: 9/9 PASS
- Sealed model partition alignment: PASS
- Tracked sealed files: 0
- Git ignore protection: PASS
- Final manifest structure: 11/11 PASS
- Frozen artifact fingerprints: 13/13 PASS
- Reconstructed split records: 120/120 identical
- Class distribution verification: 9/9 PASS
- Final index reproducibility: 7/7 PASS
- Maximum dense embedding difference: 0.0

### Limitations
- Sealed semantic review remains unconfirmed.
- Sealed partition contains no carries examples.
- Complete sealed two-hop evaluation is unavailable.
- Predicted graph audit remains pending until baseline extraction.
- Original candidate-pair data contains held-out annotations.
- Dense model revision is not pinned.
- Reproducibility verified in the current environment.

### Status
Task 4 implementation and automated validation completed.
Private semantic review confirmation remains pending.

## Day 9 Summary

Primary deliverable: Output/split_index.json
Revision: Day9-v1.0

All four task implementations are complete.
Available automated validation checks passed.
Outstanding semantic and predicted-graph reviews are documented.

## Next Milestone

Day 10 - Baseline Relation Extraction
Primary output: Output/baseline_edges.csv

