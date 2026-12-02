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
