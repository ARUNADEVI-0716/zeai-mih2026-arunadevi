# ASTRA-KG — Known Limitations

Candidate: P03_D18_final_v1
Selected setting: B - Improved

## Dataset and evaluation

1. The annotated dataset contains only 120 candidate pairs.
2. Development evaluation contains 26 relation pairs.
3. Sealed evaluation contains only 21 relation pairs.
4. The sealed partition contains no carries examples.
5. Complete sealed two-hop evaluation is unavailable.
6. Unsupported sealed retrieval rejection was not evaluated.

## Model and reasoning

7. Semantic validation uses clause-level heuristics.
8. Evidence validation depends on annotated candidate-pair
   membership.
9. Arbitrary unseen mission questions are not guaranteed.
10. Independent sealed semantic review remains pending.
11. Retrieval ranking metrics do not establish final
    answer correctness.

## Deployment and reproducibility

12. Clean-environment rehearsal covers standalone inference.
13. Streamlit UI equivalence was not verified during
    the clean-environment rehearsal.
14. Retrieval-index rebuilding was not rehearsed.
15. Source redistribution permissions remain unverified.
16. No explicit project license was identified.

## Safe failure behavior

When a required graph relationship or source passage
is missing, the system returns insufficient_evidence
unless another valid supported path is available.

The final candidate does not fabricate missing graph
relationships or unsupported answers.

## Future improvements

- Expand mission-family coverage.
- Include all relation classes in independent evaluation.
- Evaluate complete sealed two-hop questions.
- Evaluate unsupported retrieval rejection.
- Improve semantic validation beyond clause-level rules.
- Verify UI integration with the frozen final pipeline.
- Review source licensing and redistribution permissions.
