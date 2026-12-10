# Day 14 - Test Failure Handling

## Project: P03 Space Mission Knowledge Graph

## Task 1 - Failure Selection and Expected Handling

- Reused the existing Day 1 Python environment.
- Successfully initialized the Day 13 inference pipeline.
- Reproduced 18 predicted edges, with 16 accepted
  and 2 rejected edges.
- Selected missing second-hop evidence as the failure mode.
- Documented expected handling before modifying code.
- Reproduced the normal ChaSTE answer with both source passages.
- Temporarily removed edge BE002 from a graph copy.
- Verified that the existing pipeline returned insufficient evidence.
- Temporarily removed source card SENT001 from an evidence index copy.
- Identified a KeyError when supporting evidence was unavailable.
- Defined safe fallback behaviour for missing source evidence.
- Preserved the original graph and evidence index.
- No existing implementation code was modified.
- Sealed test data was not evaluated.

### Observed Results

| Scenario | Observed Behaviour |
|---|---|
| Complete two-hop path | supported_candidate |
| Missing second edge | insufficient_evidence |
| Missing supporting source card | KeyError |

### Required Improvement

Add an evidence guard that prevents unsupported answers
and records the affected record ID and failure reason.

### Base Git Revision

02790a972df4b22a8783839819ae55926e4fd35d

Status: PASS
