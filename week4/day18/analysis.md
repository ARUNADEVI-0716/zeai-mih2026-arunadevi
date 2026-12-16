## Day 18 — Select and Evaluate the Final Model

### Task 1 — Understanding the Improvement

From the previous day's analysis, I understood that even when a predicted relationship has source evidence, it may not always be semantically correct.

In my project, the model incorrectly predicted that the ChaSTE instrument measures seismic activity because both were mentioned in the same sentence. However, they belonged to different clauses.

I understood that checking whether two entities appear in the same sentence is not always sufficient to validate their relationship.

To overcome this problem, I selected clause-level semantic validation as the improvement. This helps identify incorrect `measures` relationships when the entities are explicitly mentioned in different clauses.

However, I also understood that this approach has limitations because some valid relationships may be expressed across different clauses.

### Task 2 — Understanding Model Selection

I compared the existing pipeline with the improved pipeline using the same development data.

The existing pipeline correctly predicted 25 out of 26 relation pairs, whereas the improved pipeline correctly predicted all 26 pairs.

From this comparison, I understood that improving the validation logic can improve the overall pipeline performance without retraining the model.

I also checked whether the improvement affected the existing graph reasoning and missing-edge handling. All four two-hop development questions and six stress regression cases passed.

This helped me understand that an improvement should not only correct an existing error but also preserve the functionality that was already working correctly.

I selected the improved linear model pipeline as the final candidate and froze its configuration and required assets before evaluating the sealed data.

### Task 3 — Understanding Sealed Evaluation

Until today, I had been using development data to compare models, identify errors and improve the pipeline.

I understood that sealed data should be kept separate during development because using it to select or improve a model would affect the reliability of the final evaluation.

I evaluated the frozen candidate on 21 sealed relation pairs without changing the model or its decision rules. All 21 predictions were correct, resulting in 100% relation accuracy.

However, the macro F1 score was 0.666667 even though the accuracy was 100%.

From this result, I understood that accuracy and macro F1 measure different aspects of model performance. Since the sealed partition did not contain any `carries` examples, that class received a zero F1 score under the fixed three-class evaluation.

Therefore, I cannot conclude that the model performs equally well on all three relationship classes based on this sealed evaluation alone.

I also evaluated the existing dense retrieval method. Initially, the development retrieval rankings did not match because I was searching only within the development split. After using the complete indexed corpus, all eight reference rankings matched.

This helped me understand that reproducing an experiment requires using the same model, data, ranking scope and evaluation settings.

The sealed retrieval evaluation achieved 75% Hit@1 and 100% Hit@3 for the eight answerable questions.

I understood that retrieving the correct evidence and generating a correct final answer are different tasks. Successful evidence retrieval alone does not guarantee correct final answers or rejection of unsupported questions.

### Task 4 — Understanding Final Evaluation and Reproducibility

I generated the final evaluation summary and verified the frozen candidate assets, sealed data and retrieval indexes using their checksums.

From this task, I understood the importance of recording the exact model configuration, Git revision, evaluation results and limitations.

Checksum verification helped me confirm that the frozen assets and sealed files remained unchanged after evaluation.

I also understood that reporting limitations is important even when the model achieves high accuracy. My sealed dataset contains only 21 relation pairs from one mission family, and complete two-hop answering and unsupported-question rejection were not evaluated on sealed data.

### Overall Understanding

From today's tasks, I understood the complete process of selecting an improvement, comparing different settings, freezing a final candidate and evaluating it on held-out data.

I learned that final model selection should be based on development performance rather than sealed test results.

I also understood that a model achieving 100% accuracy on a small evaluation dataset does not necessarily mean that it will perform correctly on every unseen input.

The final pipeline combines relation prediction, typed graph reasoning, evidence validation and semantic validation. Each component contributes to improving the reliability of the knowledge graph and its evidence-grounded answers.
