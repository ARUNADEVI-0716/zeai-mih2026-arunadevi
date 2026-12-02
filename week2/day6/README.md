# Day 6 - Project Scope and Acceptance Criteria

Date: 30/11/2026
Project: P03 - Space Mission Knowledge Graph

## Objective

The objective is to develop a source-backed knowledge graph
that answers questions about spacecraft, scientific instruments
and the observables measured by those instruments.

## Task 1 - Project Scope and Graph Schema

### Implementation

- Reviewed the project requirements and identified the target users.
- Defined the main entity types: Mission, Spacecraft, Instrument
  and Observable.
- Defined directed relationships such as carries and measures.
- Identified the information required to answer science-related
  questions using source evidence.
- Documented the project boundaries and unsupported scenarios.

### Example

Chandrayaan-3 --carries--> ChaSTE
ChaSTE --measures--> Lunar temperature

### Output

- graph_schema.md
- P03_Space_Mission_Knowledge_Graph.md

Status: Completed

## Task 2 - Source Identification and Inventory

### Implementation

- Explored NASA and ISRO mission information sources.
- Identified relevant spacecraft and instrument information.
- Recorded source URLs and the information available from each source.
- Distinguished supported information from information that
  requires further verification.
- Used Chandrayaan-3 and the ChaSTE instrument as an initial example.

### Output

- source_inventory.csv

Status: Completed

## Task 3 - Acceptance Criteria

### Implementation

Defined acceptance cases to evaluate whether the knowledge
graph returns supported answers and handles unsupported
questions correctly.

| Question | Expected Result | Observed Result |
|---|---|---|
| Which instrument measures lunar temperature on Chandrayaan-3? | ChaSTE | Supported |
| Which instrument measures atmospheric pressure on Chandrayaan-3? | Insufficient evidence | Insufficient evidence |
| Does ChaSTE carry Chandrayaan-3? | No | Invalid direction |

Tested the direction of graph relationships to ensure that
reversing a valid relationship does not produce an incorrect answer.

### Output

- acceptance_cases.csv

Status: Completed

## Task 4 - Architecture and Reusable Graph Logic

### Implementation

- Defined the initial architecture for the knowledge graph.
- Practised representing directed edges using adjacency lists.
- Implemented and tested two-hop graph traversal.
- Checked whether relationship direction was preserved.
- Tested supported and unsupported queries.
- Prepared architecture documentation and recorded the results.

### Output

- architecture.md
- run_log.md
- Practice notebook

Status: Completed

## Final Results

- Graph schema defined.
- Three acceptance cases evaluated.
- Directed relationship checks passed.
- Two-hop traversal checks passed.
- Project scope and architecture documented.

## Implementation Reference

Branch: project-implementation

Original implementation commit: dff6f10

## Detailed Analysis

[View analysis](analysis.md)
