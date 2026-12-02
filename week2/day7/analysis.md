# Day 7 – Data Ingestion: Analysis Report

**Project:** Space Mission Knowledge Graph  
**Date:** 01/12/2026

## 1. Objective

The objective of Day 7 was to understand how raw data from different sources can be collected, cleaned, validated and converted into structured records for building a knowledge graph.

## 2. Concepts Learned

### Data Ingestion

I learned how to collect information from external sources and convert unstructured information into a consistent format. For my project, I collected mission and instrument-related information from official NASA and ISRO websites.

### Data Cleaning and Validation

I understood the importance of identifying duplicate records, missing fields and invalid inputs before using the data. I also learned how rejected records can be stored separately for further inspection instead of silently removing them.

### Fact Cards and Relation Annotation

I learned how to represent source information as structured fact cards containing sentence IDs, entity IDs, source URLs and mission family IDs.

I worked with three relation labels:

- **carries:** Represents the relationship between a spacecraft and its instrument.
- **measures:** Represents the relationship between an instrument and an observable.
- **unrelated:** Indicates that neither of the target relationships is supported for the given entity pair.

I also understood why the direction of a relationship matters when constructing a knowledge graph.

### Source Attribution

I learned how to trace extracted information back to its original source. This helps improve the reliability of the knowledge graph and allows users to verify the evidence behind an answer.

### Data Splitting

I grouped related records by mission family and assigned different families to training, validation and testing sets. This helps reduce data leakage between datasets.

### Checksums and Reproducibility

I understood how SHA-256 checksums can be used to verify file integrity. I also learned how a reusable parser helps reproduce the same normalized outputs from the same input records.

## 3. Implementation and Results

The data ingestion process produced the following results:

| Metric | Result |
|---|---:|
| Mission families | 5 |
| Source pages collected | 13 |
| Raw annotation records | 41 |
| Accepted fact cards | 40 |
| Candidate relation pairs | 120 |
| Rejected records | 1 |
| Duplicate records | 0 |
| Output checksum verification | Passed |

The parser successfully reproduced the normalized records, candidate pairs, reject log and reconciliation report.

## 4. Challenges Faced

- Encountered an invalid source URL while collecting Hubble instrument information and resolved it using an alternative official NASA page.
- Handled missing and malformed input records.
- Corrected local file path dependencies while integrating Day 6 and Day 7 implementations.
- Identified missing historical dependencies in the Day 6 practice notebook.

## 5. Project Integration

I combined the required Day 6 and Day 7 files into a cumulative project implementation. The Day 6 graph schema, source inventory and acceptance cases were retained and connected with the Day 7 normalized dataset and reusable parser.

The combined parser was tested successfully, and all four generated output files matched the original output checksums. The implementation was pushed to the project-implementation branch on GitHub.

## 6. Key Takeaways

Today's tasks helped me understand that data ingestion is not just about collecting data. It also involves maintaining data quality, validating relationships, preserving source evidence and ensuring reproducibility.

The structured dataset prepared today will serve as the foundation for alias handling and relation feature extraction in Day 8.

## 7. Further Verification

The normalized dataset and parser have been verified. Full notebook execution, source checksum verification within the combined folder and detailed semantic review of relation annotations remain to be confirmed.
