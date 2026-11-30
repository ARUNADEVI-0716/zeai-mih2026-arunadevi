# Space Mission Knowledge Graph

## Schema Version
Version: 1.0
Date: 30 November 2026
Project ID: P03

## Objective
Answer science writers' questions about what a spacecraft
carries and what an instrument measures, with source evidence
for each supported relationship.

## Target User
Science writer.

## Prediction Unit
One ordered subject-object pair with a source sentence.

## Entity Types
- Mission: A space exploration or research mission.
- Spacecraft: A vehicle or platform carrying instruments.
- Instrument: A scientific device used to collect measurements.
- Observable: A scientific property measured by an instrument.

## Directed Relation Labels

| Relation | Subject | Object |
|---|---|---|
| carries | Spacecraft | Instrument |
| measures | Instrument | Observable |
| unrelated | Candidate entity | Candidate entity |

## Relation Rules
- carries: Source evidence supports a spacecraft carrying
  an instrument.
- measures: Source evidence supports an instrument measuring
  an observable.
- unrelated: Neither target relation is expressed for the
  candidate pair in the given source sentence.

Only supported carries and measures relations become
positive graph edges.

## Output Schema

| Field | Description |
|---|---|
| pair_id | Unique candidate pair identifier |
| subject_id | Starting entity identifier |
| object_id | Ending entity identifier |
| sentence_id | Supporting sentence identifier |
| family_id | Mission-based source family identifier |
| relation | Predicted relation label |

## Example Requests

### Request 1
Question: Does Chandrayaan-3 carry ChaSTE?
Expected relation: carries
Expected outcome: Supported in the illustrative graph.

### Request 2
Question: Does ChaSTE measure atmospheric pressure?
Expected outcome: Insufficient evidence.

## Two-Hop Graph Example

Chandrayaan-3 --carries--> ChaSTE
ChaSTE --measures--> Lunar temperature

This is an illustrative mission-level graph.
The final graph must distinguish the Chandrayaan-3 mission
from its Vikram Lander spacecraft.

## Sample Science Questions

1. Which instrument on Chandrayaan-3 measures lunar temperature?
   Expected answer: ChaSTE.

2. Which instrument on Chandrayaan-3 measures atmospheric pressure?
   Expected answer: Insufficient evidence.

3. Does ChaSTE carry Chandrayaan-3?
   Expected answer: No, invalid relationship direction.

## Dataset Requirements
- 40 short source-linked cards.
- 120 labelled candidate subject-object pairs.
- At least five source families.
- Public mission pages as evidence sources.

## Data Split Rules
- Group related pages by mission.
- Reserve different source families for validation and test.
- Keep gold relation labels outside retrieval search text.

## Evidence and Model Output
A predicted relation is a model output, not proof.
Every supported relationship must be traceable to a
reliable source sentence.

Insufficient evidence and invalid direction are answer
outcomes, not additional relation labels.

## Source Inventory
Inventory file: source_inventory.csv
Inventory version: 1.0

## Acceptance Criteria
See acceptance_cases.csv for three acceptance cases
with expected outcomes and justifications.

## Limitations
- Current graph examples are illustrative.
- Source sentences require manual confirmation.
- The relation prediction model is not yet implemented.
- Only three relation labels are within the project scope.

## Uncertainty for Day 7
Determine how mission names and spacecraft names should
be normalized during source-card ingestion.

## Next Working Day
Day 7 - Source-card ingestion.
Primary output: cards.jsonl.
