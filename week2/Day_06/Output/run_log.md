# Day 6 - Run Log

## Project Details
Project ID: P03
Project: Space Mission Knowledge Graph
Date: 30 November 2026
Schema version: 1.0
Python version: 3.11.9

## Task 1 - Directed Relations
- Defined the target user and prediction unit.
- Defined entity types and three relation labels.
- Prepared supported and unsupported example requests.

Status: Completed

## Task 2 - Two-Hop Questions
- Created a sample directed graph.
- Implemented adjacency lookup and two-hop traversal.
- Tested supported and unsupported questions.
- Prepared a source inventory containing three source pages.

Status: Completed for the Day 6 sample scope.

## Task 3 - Edge Direction
- Tested original and reversed relationships.
- Defined three acceptance cases.
- Distinguished relation labels from answer outcomes.
- Verified the acceptance cases CSV.

Status: Completed

## Task 4 - Versioned Scope
- Created graph schema version 1.0.
- Added source inventory versioning.
- Created the named project brief.
- Saved reusable graph functions.

Status: Implemented

## Test Results
- Endpoint reversal test: PASS
- Acceptance cases CSV verification: PASS
- Adjacency function: PASS
- Two-hop traversal function: PASS
- Edge direction function: PASS
- Reusable module verification: PASS

## Generated Files
- Output/graph_schema.md
- Output/source_inventory.csv
- Output/acceptance_cases.csv
- Output/P03_Space_Mission_Knowledge_Graph.md
- Output/run_log.md
- src/graph_utils.py

## Limitations
- Graph tests use illustrative data.
- Sample evidence verified for S01 and S02.
- Full dataset evidence verification is pending.
- Relation classification model is not yet implemented.

## Final Verification
- Day 5 handoff inspection: PASS
- Project architecture: Created
- ISRO source S01: Verified
- ISRO source S02: Verified
- ISRO source S03: Pending review
- Source-backed sample graph traversal: PASS

## Pending Checks
- Restart the notebook and execute all cells.
- Mentor scope approval.

## Uncertainty for Day 7
Distinguishing mission names from spacecraft names
during entity normalization.

## Next Step
Source-card ingestion and generation of cards.jsonl.

## Additional Output
- Output/architecture.md
