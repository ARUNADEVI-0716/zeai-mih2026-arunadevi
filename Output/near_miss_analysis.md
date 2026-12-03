# Day 9 - Retrieval Near-Miss Analysis

## Case 1: DEV001

Question: What does the ChaSTE instrument measure?

Lexical ranking:
1. SENT002 - 0.539046
2. SENT036 - 0.497792
3. SENT014 - 0.196887

Dense ranking:
1. SENT014 - 0.326791
2. SENT002 - 0.301277
3. SENT036 - 0.269509

Acceptable evidence:
SENT001, SENT005, SENT036.

### Findings

Both methods recovered acceptable evidence within
the top three results but failed at rank one.

The lexical vocabulary recognized only 2 of 11
query terms, giving 18.18% vocabulary coverage.

The term "chaste" was absent from the vocabulary
because TF-IDF was fitted on training sentences.

Generic terms contributed to irrelevant rankings.

Dense retrieval also confused instruments from
different mission families.

## Case 2: DEV007

Question: What property does Pragyan investigate
using its APXS instrument?

Dense retrieval recovered SENT006 at rank three.

SENT006 identifies APXS as a rover payload but
does not explain its measurement capability.

The query passes Hit@3 but fails complete
two-hop evidence coverage.

## Recommendations

- Investigate alias-aware query processing.
- Evaluate alternative lexical vocabulary strategies.
- Explore hybrid retrieval and reranking.
- Retrieve evidence for both relationship hops.
- Verify mission-context mappings.
- Reject answers with insufficient supporting evidence.

No retrieval settings were changed during this review.

## Evaluation limitations

- Only eight answerable development queries were evaluated.
- Hit@3 does not establish answer correctness.
- Two-hop judgments depend on mission-context mappings.
- Unsupported-query rejection is not evaluated here.
- Sealed queries were not used for retrieval tuning.
