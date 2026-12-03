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
