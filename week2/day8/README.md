# Day 8 – Features and Evidence Preparation

## Project: P03 – Space Mission Knowledge Graph

### Objective

The objective of Day 8 was to transform the structured mission data collected during Day 7 into reusable relation features while maintaining traceability to the original source sentences. The work focused on entity aliases, mention extraction, ambiguous entity resolution, evidence validation and reproducible feature generation.

## Task 1 – Entity Aliases

### Implementation

- Reviewed the 40 source cards and 120 candidate pairs generated during Day 7.
- Identified entity names, abbreviations and alternative names across five mission families.
- Created an alias dictionary containing 10 entity records.
- Normalized aliases using case folding and whitespace removal.
- Identified ambiguous aliases such as FGS and Rover.
- Implemented context-based alias resolution using mission family IDs.
- Manually calculated and verified the character offsets of ChaSTE in its source sentence.
- Identified fields that should be excluded from predictive features to prevent data leakage.

### Results

| Metric | Result |
|---|---|
| Entity alias records | 10 |
| Ambiguous aliases identified | 2 |
| Alias dictionary version | 1.0 |
| Manual offset verification | PASS |

### Output

- `alias_dictionary.csv`
- Initial feature preparation notes in `run_log.md`

**Status: Completed**

## Task 2 – Mention Locations and Relation Features

### Implementation

Implemented a mention extraction function using regular expressions to identify entity mentions within their original source sentences.

The extracted evidence included the original mention, normalized text, start and end offsets, entity type, mission family and source URL.

Initially, two entity mentions could not be recovered through exact matching. These were handled using explicit contextual mappings:

| Entity | Contextual mention |
|---|---|
| OBS_PLASMA_VARIATION | its variations |
| OBS_CHEMICAL_COMP | chemical and mineral makeup |

For each candidate pair, the following predictive features were generated:

- Subject entity type
- Object entity type
- Entity mention order
- Character distance
- Lexical distance
- Intervening text
- Subject-before-object indicator

When an entity appeared multiple times in a sentence, the closest valid mention pair was selected using a deterministic ranking method.

A feature dictionary was also created to document each column's data type, description, role, unit and missing-value behaviour.

### Results

| Metric | Result |
|---|---|
| Candidate pairs processed | 120 |
| Evidence spans extracted | 120 |
| Feature columns | 20 |
| Predictive features | 7 |
| Subject-before-object pairs | 80 |
| Object-before-subject pairs | 40 |
| Unresolved mentions | 0 |
| Failed candidate pairs | 0 |

Gold relation labels were excluded from the generated feature dataset to prevent target leakage.

### Outputs

- `pair_features.csv`
- `evidence_map.csv`
- `feature_dictionary.csv`

**Status: Completed**

## Task 3 – Ambiguous Names and Evidence Validation

### Implementation

Selected five candidate pairs representing the five mission families and verified their subject and object mentions by recovering the original text using character offsets.

A deliberately incorrect offset was introduced in a temporary copy to ensure that the validation function could detect invalid evidence.

Ambiguous aliases were tested both with and without mission context.

### Alias Resolution Results

| Alias | Mission context | Result |
|---|---|---|
| FGS | No context | AMBIGUOUS |
| FGS | James Webb | INS_WEBB_FGS |
| FGS | Hubble | INS_HUBBLE_FGS |
| Rover | No context | AMBIGUOUS |
| Rover | Chandrayaan-3 | SC_PRAGYAN |
| Rover | Perseverance | SC_PERSEVERANCE |
| Unknown | No context | NOT_FOUND |

### Validation Results

| Test | Result |
|---|---|
| Valid evidence traces | 5/5 PASS |
| Deliberate failure detection | 1/1 PASS |
| Alias resolution tests | 7/7 PASS |
| Total successful tests | 13/13 |

The deliberate failure test recovered `haSTE` instead of `ChaSTE`, and the validation function correctly detected the mismatch.

### Outputs

- `trace_checks.csv`
- `alias_checks.csv`

**Status: Completed**

## Task 4 – Rebuild Checks and Reproducibility

### Implementation

Converted the feature extraction functions into a reusable Python module named `build_features.py`.

The module supports standalone execution through command-line arguments and generates the feature dataset and evidence map using the Day 7 source cards, candidate pairs, contextual mappings and alias dictionary version information.

The regenerated files were stored in a separate verification directory to avoid modifying the original outputs.

Reproducibility was verified using:

- SHA-256 checksum comparison.
- Pandas DataFrame content comparison.
- Feature and evidence row-count validation.
- Unique candidate pair validation.
- Evidence offset verification.
- Versioned feature snapshots and source fingerprints.

### Version Information

| Component | Version |
|---|---|
| Alias dictionary | 1.0 |
| Feature snapshot | 1.0 |
| Offset convention | 1.0 |
| Source snapshot | Day 7 – e5f29ee |

### Rebuild Results

| Validation | Result |
|---|---|
| Standalone module execution | PASS |
| Regenerated feature rows | 120 |
| Regenerated evidence spans | 120 |
| Pair features checksum comparison | PASS |
| Evidence map checksum comparison | PASS |
| Dataset content comparison | PASS |

Both regenerated datasets were byte-for-byte identical to their original versions.

### Outputs

- `src/build_features.py`
- `contextual_mentions.csv`
- `feature_snapshot.json`
- `rebuild_checks.csv`
- Updated `feature_dictionary.csv`
- Updated `run_log.md`

**Status: Completed**

## Tools and Technologies Used

- Python 3.11.9
- JupyterLab
- Pandas
- Regular expressions
- JSON and CSV
- Hashlib
- Argparse
- Subprocess
- Git and GitHub

## Final Results

| Metric | Result |
|---|---|
| Implementation tasks completed | 4/4 |
| Source cards used | 40 |
| Mission families | 5 |
| Entity alias records | 10 |
| Candidate pair features | 120 |
| Evidence spans | 120 |
| Trace and alias tests | 13/13 PASS |
| Rebuild checksum checks | 2/2 PASS |
| Output file existence checks | 10/10 PASS |

## Current Limitations

- Alias resolution depends on the available mission context.
- The standalone builder validates the alias dictionary version but currently extracts mentions using annotated entity names and contextual mappings.
- Contextual mappings and manually assigned canonical names require further semantic review.
- Successful offset validation and reproducibility do not independently establish the correctness of every relation label.

## Conclusion

Day 8 successfully transformed the structured mission data into a reproducible and evidence-linked feature dataset. The generated features preserve traceability to their original sentences and provide a foundation for subsequent graph construction, data splitting and retrieval tasks.

**Implementation Status: Completed**
