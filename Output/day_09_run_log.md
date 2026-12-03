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
