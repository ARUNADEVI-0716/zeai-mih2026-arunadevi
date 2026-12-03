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

## Project Structure

- src/ - Reusable implementation code
- tests/ - Automated tests
- Data/ - Input datasets
- Output/ - Project artifacts and results
- Output/indexes/ - Lexical and dense search indexes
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

## Sealed Evaluation

The sealed evaluation contains 12 questions and 21 candidate
relation pairs from the held-out Aditya-L1 mission family.

Private evaluation files are maintained outside the working
repository. Their revision, counts and SHA-256 fingerprints
are recorded in the sealed manifest.

Sealed questions and judgments must not be used for training,
retrieval tuning or prompt construction.

## Limitations

- The sealed partition contains no carries examples.
- Complete sealed two-hop evaluation is unavailable.
- Private sealed semantic review remains unconfirmed.
- Predicted-graph leakage verification remains pending.
- Upstream annotation independence is not fully verified.
- Original candidate-pair data contains held-out annotations.
- Training-only TF-IDF may miss unseen mission-specific terms.
- Unsupported-query rejection has not yet been evaluated.
- The pretrained embedding model revision is not pinned.
- Reproducibility has been verified in the current environment.
- Full notebook reruns and detailed raw-source verification
  remain pending.

## Next Stage

Day 10 - Baseline Relation Extraction

- Train baseline relation extraction models.
- Evaluate relation predictions using frozen partitions.
- Generate predicted graph relationships.
- Complete the predicted-graph leakage audit.

Expected primary output: Output/baseline_edges.csv
