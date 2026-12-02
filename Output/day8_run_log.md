# Day 8 - Alias and Relation Features

## Task 1 - Entity Aliases

### Implementation
- Loaded 40 fact cards and 120 candidate pairs.
- Identified 66 unique entity IDs.
- Created an alias dictionary for 10 entities.
- Used casefold() for case-independent comparison.
- Identified FGS and Rover as ambiguous short names.
- Used mission family context to resolve ambiguous aliases.

### Hand Calculation
Card ID: C001
Entity ID: INS_CHASTE
Original mention: ChaSTE
Normalized mention: chaste
Start offset: 45
End offset: 51
Mention length: 51 - 45 = 6
Recovered text: ChaSTE
Verification: PASS

### Excluded Fields

- relation: Excluded from predictor features because it
  contains the gold target label and may cause data leakage.

- pair_id, card_id and sentence_id: Retained as identifiers,
  not used as predictor features.

- source_url: Retained for evidence attribution,
  not used as a predictor feature.

- family_id: Retained for context disambiguation and
  dataset grouping, not used as a direct predictor.

### Results
- Alias dictionary entities: 10
- Ambiguous short names: 2
- Missing candidate pair values: 0
- Duplicate pair IDs: 0
- Context disambiguation: PASS
- Original offset recovery: PASS

### Limitations
Some canonical full names require additional source verification.

Status: Completed


## Task 2 - Mention Locations

### Implementation
- Extracted entity mentions using regular expressions.
- Preserved original text and character offsets.
- Recovered two missing mentions using contextual mapping.
- Selected the closest mention pair deterministically.
- Calculated lexical distance, character distance and entity order.
- Generated features without using gold relation labels.

### Results
- Annotated entity occurrences: 119
- Extracted mention spans: 120
- Contextually recovered mentions: 2
- Unresolved mentions: 0
- Verified offsets: 120/120
- Candidate pairs: 120
- Generated feature rows: 120
- Failed pairs: 0
- Missing values: 0
- Subject before object: 80
- Object before subject: 40

### Validation
- Feature completeness: PASS
- Duplicate pair check: PASS
- Gold relation column exclusion: PASS
- Distance validation: PASS

### Limitations
- Closest mention selection is a heuristic.
- C003 uses a contextual reference: its variations.
- C039 uses a broader coordinated phrase:
  chemical and mineral makeup.
- Contextual matches are marked separately from exact matches.
- Offset verification confirms text recovery, not semantic correctness.
- Identifiers and evidence metadata are excluded from predictors.
- Redundant order features should be reviewed before training.

Status: Completed


## Task 3 - Ambiguous Names

### Implementation
- Selected five evidence traces across five mission families.
- Recovered subject and object mentions using original offsets.
- Deliberately modified one subject offset to test failure detection.
- Verified ambiguous alias resolution using mission context.
- Tested unknown alias handling.

### Results
- Valid evidence traces: 5/5 PASS
- Deliberate failure detection: 1/1 PASS
- Alias resolution checks: 7/7 PASS
- Total successful tests: 13/13

### Deliberate Failure Example
Pair ID: P001
Expected mention: ChaSTE
Recovered mention: haSTE
Expected result: FAIL
Actual result: FAIL
Failure detection: PASS

### Ambiguity Handling
- FGS without context: AMBIGUOUS
- FGS in F02: INS_WEBB_FGS
- FGS in F03: INS_HUBBLE_FGS
- Rover without context: AMBIGUOUS
- Rover in F01: SC_PRAGYAN
- Rover in F04: SC_PERSEVERANCE
- Unknown alias: NOT_FOUND

### Limitations
- Alias resolution depends on the available mission context.
- Five sampled traces do not establish semantic correctness
  for every candidate relationship.
- The deliberately invalid offset was tested on a temporary
  copy without modifying the original dataset.

Status: Completed


## Task 4 - Rebuild Checks

### Implementation
- Created a reusable Python feature builder.
- Stored contextual mention mappings separately.
- Versioned aliases, offsets and feature snapshot.
- Rebuilt the dataset using Day 7 source files.
- Compared original and regenerated files using SHA-256.
- Verified dataset contents using pandas.

### Results
- Standalone execution: PASS
- Feature rows: 120
- Evidence spans: 120
- Pair features checksum: PASS
- Evidence map checksum: PASS
- Dataset content comparison: PASS

### Version Information
- Source version: Day 7 - e5f29ee
- Alias dictionary version: 1.0
- Feature version: 1.0
- Offset version: 1.0
- Example pair: P001
- Example fingerprint: ef2dbafd4da9c6ffa11e0cf6d6a476d2f3a121db2a80c412a0eeabe795987611

### Limitations
- Alias version is validated by the builder.
- Mention extraction uses annotated names and contextual
  mappings rather than alias-based matching.
- Manual contextual mappings require semantic review.
- Reproducibility does not guarantee relation-label accuracy.

Status: Completed

## Day 8 Final Summary

- All four implementation tasks completed.
- 10 entity alias records.
- 2 ambiguous short names identified.
- 120 candidate pair feature records.
- 120 evidence spans.
- 13/13 trace and alias tests passed.
- Both rebuilt datasets match the original files.
- Gold relation labels excluded from predictor features.

Ready for Day 9 - Graph Data Splits and Search Indexes.
