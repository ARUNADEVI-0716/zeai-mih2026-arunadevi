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


---

# Day 7 - Data Ingestion

# Day 7 Project Run Log

Project ID: P03
Project Name: Space Mission Knowledge Graph

## Task 1 - Inspect Raw Inputs

### Topic learned
Fact-card schema, named fields and input validation.

### Actual input and action
Reviewed Day 6 graph schema, source inventory and
acceptance cases.

Selected five mission families and defined fact-card
and candidate-pair schemas.

### Expected parse behaviour
- EX01: Accepted because required fields are present.
- EX02: Rejected because source_url is missing.

### Observed result
- EX01: Accepted - Required fields present
- EX02: Rejected - Missing source_url

### Normalization decision
Mission and spacecraft are separate entity types.
Chandrayaan-3 is a mission, while Vikram Lander
is a spacecraft.

### Saved evidence
- raw_examples.jsonl
- run_log.md

### Source verification
Examples are based on the Day 6 ISRO inventory.
Live source verification is pending.

## Day 7 - Final Execution Summary

### Task 1 - Fact-card Schema
- Defined entity and relation schemas.
- Selected five mission families.
- Tested ordinary and malformed inputs.

### Task 2 - Relation Annotations
- Created 40 source-linked fact cards.
- Annotated 120 candidate pairs.
- Carries: 21
- Measures: 49
- Unrelated: 50
- Gold labels stored separately from retrieval text.

### Task 3 - Source Attribution
- Traced five cards to original source evidence.
- Checked structural direction of all 120 pairs.
- Raw records: 41
- Accepted records: 40
- Rejected records: 1
- Duplicate records: 0

### Task 4 - Source Checksums
- Retrieved 13 official source pages.
- Verified all 13 SHA-256 checksums.
- Checksum mismatches: 0
- Created reusable parser and annotation guide.
- Two independent parser runs produced identical files.

### Reproduction Command
python Setup/parse_cards.py --input Data/raw_annotations.jsonl --output Output

### Issues Encountered
- Initial Hubble source URL returned HTTP 404.
- Replaced it with a working official NASA URL.
- Recovery successful.

### Limitations
- Some source excerpts overlap.
- Some excerpts are clauses or table entries.
- Semantic annotation review is not yet fully completed.
- Structural checks and reproducibility checks passed.

### Status
All automated implementation checks passed.

