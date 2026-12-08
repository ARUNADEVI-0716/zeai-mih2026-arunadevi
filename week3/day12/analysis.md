# Day 12 – Build the Second Component

## Project Title

Space Mission Knowledge Graph

## Objective

The objective of today's task was to build a graph reasoning component using the relationship predictions generated on Day 11. The component should validate relationships, connect related entities, and return answers with supporting source evidence.

## Task 1 – Error Analysis and Decision Rules

I analysed the prediction errors from the linear and neural models developed on Day 11.

I observed that both models predicted some invalid relationships between spacecraft, instruments, and observable properties.

To handle these errors, I defined two validation rules:

- A spacecraft can carry an instrument.
- An instrument can measure an observable property.

These rules helped remove structurally invalid relationships before building the graph.

## Task 2 – Component Implementation

I implemented a typed adjacency list to store and connect valid relationships.

The component connects two relationships to perform two-hop reasoning.

For example:

Vikram → carries → ChaSTE → measures → Lunar temperature

I also included source passages, source URLs, record IDs, and confidence scores for each relationship.

If a required relationship is missing, the component returns insufficient evidence instead of generating an unsupported answer.

## Task 3 – Performance Comparison

I compared the performance of both models with and without the second component using the same 26 development records.

| Model | Without Component | With Component |
|---|---:|---:|
| Linear | 88.46% | 96.15% |
| Neural | 84.62% | 92.31% |

Both models showed an accuracy improvement of 7.69 percentage points.

The number of false-positive relationships was reduced from three to one in both models.

I also evaluated four structured two-hop development questions.

| Model | Complete Answers |
|---|---:|
| Linear | 4/4 |
| Neural | 3/4 |

The linear model performed better in both relation classification and two-hop reasoning.

## Task 4 – Configuration Selection and Validation

Based on the development results, I selected the linear model with typed graph reasoning.

I created a reusable Python script to rebuild the component independently.

The original and rebuilt outputs contained the same 20 path records and had identical SHA-256 fingerprints.

I also tested a missing second-edge scenario to verify that the system returns insufficient evidence when a complete relationship chain is unavailable.

## Challenges Faced

One challenge was that some incorrect relationships satisfied the entity type rules.

For example, the model incorrectly predicted that ChaSTE measures seismicity. Since ChaSTE is an instrument and seismicity is an observable property, the relationship passed structural validation.

Another issue was that the neural model missed the relationship between Vikram and ILSA, which prevented the formation of a complete two-hop path.

## How I Handled the Challenges

I implemented entity type validation to remove structurally incorrect relationships.

I added missing-edge handling to prevent the component from returning unsupported answers.

I documented the remaining semantic error as a limitation because structural validation alone cannot identify every incorrect relationship.

## Key Learnings

- Understood how model predictions can be converted into graph relationships.
- Learned how typed adjacency lists are used to represent connected entities.
- Understood how two-hop reasoning connects multiple relationships.
- Learned how validation rules can improve model predictions.
- Understood the difference between structural and semantic correctness.
- Learned how to compare component-enabled and disabled configurations.
- Understood the importance of reproducibility and source evidence.

## Conclusion

Today's implementation helped improve relation accuracy and enabled the system to answer structured questions by connecting multiple relationships.

The linear model with graph reasoning achieved 96.15% relation accuracy and completed all four structured two-hop development questions.

The component was independently rebuilt and verified successfully. The remaining semantic limitation was documented, and the sealed test set was not evaluated.
