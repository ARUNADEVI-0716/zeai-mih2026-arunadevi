# Day 6 – Analysis Report

**Project Title:** Space Mission Knowledge Graph  
**Date:** 30/11/2026

## Introduction

Today, I started working on my assigned project, Space Mission Knowledge Graph. The main focus was to understand the project requirements, define the graph structure and decide how relationships between spacecraft, instruments and scientific observables should be represented.

## Task 1 – Directed Relations

I started by understanding how information can be represented using subject–predicate–object triples. I defined three relation labels: carries, measures and unrelated. I also identified the target user, prediction unit and the fields required in the output schema. To understand how these relationships work, I created two example questions with supported and unsupported outcomes.

## Task 2 – Two-Hop Questions

I learned how multiple relationships can be connected to answer a single question. I created a sample graph using Chandrayaan-3, ChaSTE and lunar temperature. I implemented adjacency lookup and two-hop traversal to retrieve answers from the graph.

I also prepared a source inventory containing three ISRO source pages and identified the information that could be collected from them. I understood that every relationship should have reliable source evidence rather than being based only on assumptions.

## Task 3 – Edge Direction and Acceptance Cases

I tested what happens when the subject and object of a relationship are reversed. This helped me understand why direction is important in a knowledge graph.

I created three acceptance cases covering a supported question, an unsupported question and a reversed relationship. I also learned the difference between an unrelated entity pair and a question with insufficient evidence.

## Task 4 – Versioned Scope

I consolidated the work from the previous tasks and created the graph schema with version 1.0. I documented the project scope, entity types, relation rules, dataset requirements and acceptance criteria.

I created reusable Python functions for adjacency construction, two-hop traversal and relationship checking. All the function tests passed successfully.

I also reviewed the Day 5 handoff files and used the concepts of evidence retrieval, source references and evaluation to prepare the architecture for this project.

## Files Created

- graph_schema.md
- source_inventory.csv
- acceptance_cases.csv
- P03_Space_Mission_Knowledge_Graph.md
- architecture.md
- run_log.md
- graph_utils.py

I verified the generated files and restarted the notebook to execute all the cells again.

## Key Learnings

- How knowledge graphs represent information using entities and directed relationships.
- How adjacency lookup and two-hop traversal work.
- Why source evidence is important for generating reliable answers.
- How acceptance cases help verify the expected behaviour of a system.
- How reusable functions and versioned documentation help in further project development.

## Challenges and Observations

While defining the relationships, I noticed that mission names and spacecraft names should be treated separately. For example, Chandrayaan-3 is a mission, while Vikram is its lander. This distinction needs to be handled properly during data collection and entity normalization. Further source verification is also required.

## Conclusion

Today's work helped me understand the overall project and establish a foundation for building the knowledge graph. I have completed the initial schema, sample graph implementation and documentation. The next step is to collect source-linked evidence cards and prepare the actual project dataset.
