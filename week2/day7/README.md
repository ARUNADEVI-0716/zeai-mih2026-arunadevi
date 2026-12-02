# Day 7 - Data Ingestion

Date: 01/12/2026
Project: P03 - Space Mission Knowledge Graph

## Objective

Convert mission and instrument information from public sources
into structured fact cards and labelled candidate relationships
that can be used in the knowledge graph.

## Task 1 - Fact-Card Schema

### Implementation

Defined a structured schema for storing source-linked facts.

The main fields include:

- card_id
- sentence_id
- family_id
- source_url
- sentence
- entities

Selected five mission families and assigned separate dataset
splits to reduce information leakage between related sources.

| Mission Family | Dataset Split |
|---|---|
| Chandrayaan-3 | Train |
| James Webb Space Telescope | Train |
| Hubble Space Telescope | Train |
| Mars Perseverance Rover | Validation |
| Aditya-L1 | Test |

Prepared two sample inputs to understand parser behaviour.

- A valid fact card containing the required fields.
- A malformed record containing a missing source URL.

The valid record was accepted and the malformed record was rejected.

### Output

- raw_examples.jsonl
- run_log.md

Status: Completed

## Task 2 - Relation Annotations

### Implementation

- Collected information from 13 NASA and ISRO source pages.
- Prepared 40 short source-linked fact cards.
- Identified entities within each card.
- Generated and labelled 120 candidate subject-object pairs.
- Included positive and negative relationship examples.
- Checked missing fields and duplicate records.

The relationship labels used were:

- carries: A spacecraft carries an instrument.
- measures: An instrument measures an observable.
- unrelated: The target relationship is not expressed for
  the selected ordered entity pair.

### Annotation Results

| Relation | Count |
|---|---:|
| carries | 21 |
| measures | 49 |
| unrelated | 50 |
| Total | 120 |

Gold relationship labels were stored separately from the
normalized fact cards to avoid label leakage.

### Output

- cards.jsonl
- candidate_pairs.csv
- rejects.csv
- raw_annotations.jsonl

Status: Completed

## Task 3 - Source Attribution

### Implementation

- Selected five fact cards for source attribution checks.
- Traced the selected cards back to their original source pages.
- Checked whether the source text supported the selected excerpts.
- Validated the subject and object entity types.
- Checked the direction of the candidate relationships.
- Prepared reconciliation counts for accepted, rejected and
  duplicate records.

### Validation Results

| Metric | Result |
|---|---:|
| Source attribution checks | 5/5 passed |
| Candidate pair structural checks | 120 |
| Invalid entity-type directions | 0 |
| Raw records | 41 |
| Accepted records | 40 |
| Rejected records | 1 |
| Duplicate records | 0 |

These checks validate source attribution for selected cards
and structural relationship rules. Detailed semantic review
of all relation labels remains pending.

### Output

- source_attribution.csv
- role_validation.csv
- reconciliation.csv

Status: Completed

## Task 4 - Source Checksums and Reproducible Parser

### Implementation

- Prepared a source manifest containing source information
  and SHA-256 checksums.
- Verified the checksums of 13 locally collected source files
  during the original data collection.
- Documented the rules used for relation annotation.
- Developed a reusable Python parser to process raw annotations.
- Implemented required-field validation and duplicate detection.
- Separated accepted records from rejected records.
- Generated normalized cards and labelled candidate pairs.
- Executed the parser twice and compared the output checksums.

### Reproducibility Results

| Output File | Checksum Comparison |
|---|---|
| cards.jsonl | PASS |
| candidate_pairs.csv | PASS |
| rejects.csv | PASS |
| reconciliation.csv | PASS |

### Parser Execution

After repository restructuring, the parser can be executed using:

    python src/parse_cards.py --input Data/raw_annotations.jsonl --output Output

### Output

- source_manifest.csv
- relation_annotation_guide.md
- src/parse_cards.py
- run_log.md

Status: Completed

## Final Results

| Metric | Count |
|---|---:|
| Mission families | 5 |
| Source pages | 13 |
| Raw records | 41 |
| Accepted fact cards | 40 |
| Rejected records | 1 |
| Duplicate records | 0 |
| Candidate relationship pairs | 120 |

## Additional Repository Improvements

On 02/12/2026, the Day 6 and Day 7 implementation was
restructured into a single growing project.

- Organized reusable code under src/.
- Created an automated parser reproducibility test.
- Added project documentation and .gitignore.
- Verified all four parser output checksums after restructuring.
- Successfully pushed the updated implementation to GitHub.

## Pending Verification

- Full notebook execution after restructuring.
- Detailed semantic review of all relation annotations.
- Raw source verification within the restructured repository.

## Implementation Reference

Branch: project-implementation

Day 7 integration commit: e042d4f

Repository restructuring commit: e5f29ee

## Next Stage

Day 8 - Alias and Relation Features

## Detailed Analysis

[View analysis](analysis.md)
