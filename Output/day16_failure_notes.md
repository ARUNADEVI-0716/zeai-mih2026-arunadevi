# Day 16 - Highest-Priority Failure

## Record Identification

- Pair ID: P104
- Edge ID: BE014
- Sentence ID: SENT036
- Family: F01
- Split: Development
- Priority: High

## Expected and Observed Results

Expected relation: unrelated

Observed relation: measures

Incorrect relationship:
ChaSTE measures seismicity.

Correct relationship:
ILSA measures seismicity.

## Source Evidence

Lander payloads: Chandra’s Surface Thermophysical Experiment (ChaSTE) to measure the thermal conductivity and temperature; Instrument for Lunar Seismic Activity (ILSA) for measuring the seismicity around the landing site

## Failure Diagnosis

Both the linear and neural models incorrectly
associated ChaSTE with seismicity.

Linear confidence: 90.67%
Neural confidence: 99.37%

The entities appear in separate clauses of the
same source passage.

The incorrect relationship passed entity type
validation and source-record validation.

The primary failure is semantic relation
classification, with a contributing limitation
in graph decision logic.

Individual feature contributions have not been
experimentally isolated.

## Day 17 Proposed Improvement

Investigate clause-aware semantic evidence
validation for instrument-observable relationships.

Do not reject all cross-clause relationships.

P101 is a valid carries relationship that crosses
a semicolon.

P102 is a valid measures relationship within
the same clause.

Use these records as regression checks when
investigating the improvement.

## Evaluation Constraints

- Preserve the frozen Day 16 benchmark.
- Use development records only.
- Do not tune using sealed test labels.
- Verify that valid relationships are preserved.
- Compare results against the original baseline.
- Record any newly introduced errors.

## Current Status

Failure identified and documented.

No model retraining or decision logic modification
was performed during Day 16.
