# Day 17 – Analysis and Understanding

## What I Understood

Today, I understood how stress testing helps evaluate whether an existing model and inference pipeline can handle unexpected changes in the input.

A model performing well under normal conditions does not necessarily mean that it will perform well when some information is missing. Stress testing helps identify how reliable the system is under such conditions.

## Understanding the Missing Second Edge

In my project, a two-hop answer depends on two relationships: the spacecraft carrying an instrument and the instrument measuring an observable.

I understood that even when the first relationship is available, the system cannot provide a complete answer if the required second relationship is missing.

For example, Vikram carries the ChaSTE instrument, which measures thermal conductivity and temperature. When I removed the relationship connecting ChaSTE to temperature, the pipeline returned insufficient evidence because it could no longer support the complete answer.

This helped me understand the importance of verifying both relationships before generating a two-hop answer.

## Understanding Paired Stress Testing

I learned that paired stress testing involves comparing the same input under original and modified conditions.

Instead of training a new model, I used the existing frozen candidate and removed selected relationships from a temporary copy of the graph.

This allowed me to understand how the missing relationship affected the final decision without introducing changes to the trained model or the original graph.

## Understanding Alternative Evidence Paths

I understood that removing one relationship does not always make a question unanswerable.

For example, when I removed one relationship connecting ILSA to seismicity, another valid evidence path was still available. Therefore, the system was able to preserve the original answer.

This showed me that the pipeline should check for alternative valid paths before returning insufficient evidence.

## Understanding Decision Flip Rate

Out of six stress cases, four decisions changed from supported candidate to insufficient evidence.

The decision flip rate was 66.67%.

I understood that a decision change does not always indicate an incorrect prediction. In this experiment, all four changes were necessary because the required evidence was no longer available.

Therefore, decision flip rate should be interpreted along with the expected behaviour of the system rather than treated directly as an error rate.

## Understanding Necessary and Unnecessary Reviews

I learned the difference between necessary and unnecessary reviews.

A necessary review occurs when the system cannot find sufficient evidence and correctly refuses to answer.

An unnecessary review occurs when sufficient evidence is still available, but the system incorrectly refuses to answer.

In today's experiment, all four cases requiring review were handled correctly, and both cases with alternative evidence preserved their answers.

This helped me understand that a reliable system should avoid both unsupported answers and unnecessary rejection of valid answers.

## Understanding the Remaining Weakness

Although all six stress cases passed, I understood that this does not mean the entire system is error-free.

The semantic relation error identified on Day 16 remains unresolved. The model incorrectly associates ChaSTE with seismicity even though the source passage refers to a different instrument.

This helped me understand that validating relationship types and source availability alone is not sufficient to guarantee semantic correctness.

A possible improvement is to check whether the instrument and observable are actually related within the relevant clause of the source passage.

However, this correction has only been proposed and has not yet been implemented.

## Understanding Reusability and Reproducibility

I created a reusable transformation function to remove selected second-hop relationships without modifying the original graph.

I understood that saving reusable code makes it easier to repeat the same stress experiment and perform regression testing in the future.

I also executed the complete notebook in a fresh Python kernel. This helped me verify that the implementation does not depend on variables stored in the previous notebook session.

However, a completely fresh installation from GitHub still needs to be verified.

## Understanding Sealed Test Protection

I understood why the sealed test dataset must remain unchanged throughout model development.

I verified the original checksum without using the sealed test questions for evaluation or model improvement.

This ensures that the sealed dataset remains independent for the final evaluation.

## Overall Learning

From today's tasks, I understood that evaluating a model is not limited to measuring its accuracy under normal conditions.

It is also important to check how the system behaves when evidence is missing, whether it can identify alternative evidence, and whether it can safely refuse unsupported answers.

Today's results showed that the existing inference pipeline handled all six controlled stress cases correctly. However, further testing is required to evaluate its robustness across unseen data and resolve the remaining semantic classification weakness.
