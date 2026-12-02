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
