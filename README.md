# Space Mission Knowledge Graph

## Project Objective

Build a source-backed knowledge graph that answers questions
about what a spacecraft carries and what an instrument measures.

## Current Implementation

### Day 6 - Graph Scope and Relation Labels
- Graph schema and directed relationships
- Two-hop graph traversal
- Source inventory and acceptance cases

### Day 7 - Data Ingestion
- Five mission families
- 40 source-linked fact cards
- 120 labelled candidate relation pairs
- Data validation and source attribution
- Reusable parser and reproducibility checks

## Project Structure

- src/ - Reusable implementation code
- tests/ - Automated tests
- Data/ - Input datasets
- Output/ - Project artifacts and results
- Practice/ - Daily practice notebooks

## Setup

Python 3.11

pip install -r requirements.txt

## Run the Parser

python src/parse_cards.py --input Data/raw_annotations.jsonl --output Output

## Current Results

- Raw records: 41
- Accepted cards: 40
- Rejected records: 1
- Duplicate records: 0
- Candidate pairs: 120

All four parser output checksums matched after restructuring.

## Limitations

The normalized dataset parser has been verified.
Full notebook reruns, raw source verification and detailed
semantic review remain pending.

## Next Stage

Day 8 - Alias and Relation Features
