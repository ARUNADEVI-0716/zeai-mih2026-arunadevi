# P03 - Space Mission Knowledge Graph

## Revision
Version: 1.0
Day: 6
Date: 30 November 2026

## Project Goal
Build an evidence-backed knowledge graph that answers
science writers' questions about spacecraft, instruments
and scientific observables.

## Prediction Target
Classify ordered subject-object pairs into:
- carries
- measures
- unrelated

## Planned Dataset
- 40 source-linked cards
- 120 labelled candidate pairs
- At least five mission-based source families

## Current Progress
- Defined entity types and directed relationships.
- Implemented sample adjacency lookup.
- Implemented two-hop traversal.
- Recorded three candidate source pages.
- Tested endpoint reversal.
- Defined three acceptance cases.

## Evidence Policy
Model predictions must be distinguished from verified
source evidence. Unsupported questions must return
insufficient evidence.

## Reference Files
- graph_schema.md
- source_inventory.csv
- acceptance_cases.csv

## Pending Uncertainty
Mission and spacecraft entity normalization must be
resolved during Day 7 source-card ingestion.

## Scope Status
Draft prepared for mentor review.
