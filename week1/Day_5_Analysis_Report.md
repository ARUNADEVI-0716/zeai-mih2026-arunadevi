# Day 5 – Retrieval and AI Agents

## Objective

To understand retrieval techniques, evidence-based answer generation,
query rewriting, agent workflows, and failure handling.

## Task 1 – Keyword and Concept-Based Retrieval

I combined two source cards from Day 4 with six additional cards
and created two retrieval indexes using TF-IDF and offline
concept matching.

### Retrieval Results

| Query | Method | Expected Card | Rank | Similarity Score |
|---|---|---|---|---|
| Direct | Keyword | P01 | 1 | 0.545119 |
| Direct | Offline Concept Match | P01 | 1 | 0.707107 |
| Paraphrase | Keyword | P01 | 1 | 0.302128 |
| Paraphrase | Offline Concept Match | P01 | 1 | 0.577350 |

Both methods successfully retrieved the expected card at rank 1.
However, offline concept matching maintained consistent rankings
even when the wording of the question changed.

I also examined P05 as a near-miss and understood that a high
similarity score does not necessarily mean that a source contains
the required answer.

## Task 2 – Answer Generation and Evidence Verification

I reused the prompt selected on Day 4 to test supported and
unsupported questions.

| Question | Raw Answer | Evidence Review |
|---|---|---|
| When is invoice Z17 due? | Friday [P01] | Supported |
| What is the bank account number for Z17? | Insufficient evidence | Correct abstention |

The supported answer matched the information available in P01.
For the unsupported question, the system avoided providing
information that was not present in the retrieved cards.

I learned the importance of verifying factual claims against
their sources and preserving raw answers before reviewing them.

## Task 3 – Query Rewriting and Agent Workflows

I rewrote the original paraphrased question into a more
search-friendly query.

- Original query: By which day must Z17 be paid?
- Rewritten query: Invoice Z17 payment due day

### Before and After Rewriting

| Card | Rank Before | Rank After | Score Before | Score After |
|---|---|---|---|---|
| P01 | 1 | 1 | 0.577350 | 0.707107 |
| P05 | 2 | 2 | 0.408248 | 0.666667 |
| P02 | 3 | 3 | 0.288675 | 0.471405 |

Although the similarity scores increased, the rankings remained
unchanged. The gap between the first and second ranked cards
also decreased.

This helped me understand that query rewriting does not always
improve retrieval accuracy.

### Agent Traces and Failure Handling

I examined the agent traces to understand how search and card
lookup operations were performed.

The normal workflow consisted of one search_cards call followed
by three read_card calls.

I also tested an invalid card ID, P99, which returned an
unknown_id status without fabricating evidence.

The assertion passed, confirming that each run performed
no more than three read_card calls.

## Task 4 – Testing and Project Architecture

I completed the evidence review for all three test cases.

| Test Case | Reviewed Answer | Result |
|---|---|---|
| Direct | Friday [P01] | Pass |
| Unsupported | Insufficient evidence | Pass |
| Paraphrase | Friday [P01] | Pass |

### Test Summary

- Total tests: 3
- Passed: 3
- Failed: 0
- Pending reviews: 0
- Pass rate: 100%

### Failure Retesting

I retested the failed lookup by changing the card ID from
P99 to P01.

| Parameter | Original Test | Retest |
|---|---|---|
| Card ID | P99 | P01 |
| Status | unknown_id | found |
| Evidence | None | Valid source text |

The retest passed successfully. Both the original failure
and the successful retest were preserved in traces.json.

### Project Architecture

I prepared a provisional architecture covering source loading,
evidence preparation, retrieval, answer generation, verification,
and failure handling.

I also defined the first Day 6 component and its acceptance
criteria.

Since the Week 2 project has not yet been assigned, the
architecture is based on the current invoice retrieval exercise
and will be updated once the project requirements are confirmed.

## Key Learnings

- Difference between keyword retrieval and concept-based retrieval.
- How TF-IDF and numerical text representations support retrieval.
- Importance of similarity scores, rankings, and near-miss analysis.
- Evidence-based answer generation and abstention.
- Effect of query rewriting on retrieval performance.
- Agent traces and tool calling.
- Bounded tool usage and graceful failure handling.
- Importance of preserving original failures during retesting.
- Project architecture planning and measurable acceptance criteria.

## Generated Outputs

- cards.csv
- rankings.csv
- tests.csv
- traces.json
- architecture.md
- Executed workflow.ipynb

## Execution Mode

All exercises were performed in offline mode using TF-IDF,
predefined concept matching, and authored candidate answers
rather than live neural models.

## Conclusion

Today's tasks helped me understand how a retrieval-based AI
system works, from finding relevant information to producing
and verifying answers.

I also learned how to monitor agent operations, handle failures,
compare retrieval techniques, and evaluate system reliability.

All four assigned tasks were completed successfully. The notebook
was restarted and executed from top to bottom without errors
or pending reviews.
