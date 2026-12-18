# Space Mission Knowledge Graph — Final Release

## Project details

- Intern: Arunadevi M
- Project ID: P03
- Project: Space Mission Knowledge Graph
- Candidate: P03_D18_final_v1
- Release tag: P03-v1.0.0
- Selected model: Linear baseline
- Selected setting: B - Improved

## Final results

| Metric | Result |
| --- | --- |
| Development relation accuracy | 26/26 (100%) |
| Development macro F1 | 1.0000 |
| Sealed relation accuracy | 21/21 (100%) |
| Sealed macro F1 | 0.6667 |
| Complete two-hop development answers | 4/4 |
| Missing-edge regression | 6/6 PASS |
| Final demonstration validation | 10/10 PASS |
| Fresh folder replay | 2/2 exact match |
| Frozen asset integrity | 24/24 PASS |
| Required release files | 33/33 |

## Execution command

python Output/run_day19_release.py --input Output/day19_sample_input.json --output Output/day19_observed_output.json

## Demonstration

D19_DEMO001:
Vikram -> carries -> ChaSTE -> measures -> Lunar temperature

Answer: ChaSTE
Status: supported_candidate
Evidence: SENT005 and SENT001

D19_DEMO002:
The second edge BE002 is removed from a temporary graph.

Answer: Insufficient evidence
Status: insufficient_evidence

## Metric denominator

The complete two-hop answer fraction is calculated
over all four registered two-hop development questions.

Result: 4/4 = 100%.

## Outstanding limitations

- Restricted natural-language question patterns.
- Original Day 6 questions require structured input
  or backend validation.
- Limited annotated mission dataset.
- Heuristic semantic validation.
- No carries examples in the sealed relation partition.
- Complete sealed two-hop evaluation unavailable.
- Unsupported sealed retrieval rejection not evaluated.
- UI and retrieval-index rebuilding were outside the
  fresh folder replay scope.
- Source redistribution permissions remain unverified.

## Reproducibility

The candidate passed standalone replay, clean-environment
rehearsal and fresh folder replay.

No model retraining is required.

Refer to Output/day19_release_README.md for installation
instructions and Output/model_card.md for model details.
