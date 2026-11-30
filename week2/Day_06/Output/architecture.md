# P03 - Project Architecture

Version: 1.0

## Project and User Question
A science writer asks what a spacecraft carries
or what an instrument measures.

## Permitted Data Sources
Public space mission pages.

Planned collection:
- 40 source-linked evidence cards.
- 120 labelled candidate pairs.
- At least five source families.

## Processing Architecture

| Stage | Input | Action and Output | Verification |
|---|---|---|---|
| Load sources | Public mission pages | Retain source IDs and URLs | Check missing and duplicate IDs |
| Prepare evidence | Scientific source text | Create source-linked cards | Verify original sentences |
| Predict relations | Ordered entity pairs | Predict carries, measures or unrelated | Compare with gold labels |
| Produce answers | Supported graph edges | Direct or two-hop answers | Check direction and evidence |
| Verify and record | Answers and source IDs | Save results and traces | Replay acceptance cases |

## Failure Path
Input: A question without a supported relationship.
Stop condition: No supported graph path.
User message: Insufficient evidence.
Planned trace status: insufficient_evidence.

## Strongest Current Test
Case: Endpoint reversal.
Expected: Reject the reversed carries relationship.
Observed: Reversed relationship returned False.
Evidence: Executed Day 6 workbook.

## First Day 6 Component
Directed relation schema and sample graph traversal.

## Acceptance Check
See acceptance_cases.csv for supported, unsupported
and reversed relationship cases.

## Unresolved Question
How should mission and spacecraft names be normalized
during source-card ingestion?

## Implementation Status
Schema and illustrative graph traversal are implemented.
Source ingestion, relation classification and full
evidence tracing are planned for subsequent days.
