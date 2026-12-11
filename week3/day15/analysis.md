# Day 15 – Checkpoint the Working Pipeline

## Project: P03 – Space Mission Knowledge Graph

## Objective

The objective of today's task was to verify whether the complete inference pipeline developed during Week 3 could be reproduced using the saved model and other artifacts. I also had to compare the replay results with the expected outputs and prepare a checkpoint for Day 16.

## Task 1 – Fitted Assets and Replay Inputs

I reviewed the existing model weights, configurations, retrieval indexes and inference components developed during the previous days.

I identified 21 fitted and supporting assets and recorded their file paths, sizes and SHA-256 fingerprints.

I selected three representative replay records:

- TRACE001 – Normal two-hop reasoning.
- D14_T007 – Alternative valid path.
- D14_T002 – Missing second edge.

These records were selected to verify both normal pipeline behaviour and controlled failure handling.

## Task 2 – Fresh Process Execution

I created a reusable replay script to execute the integrated inference pipeline in a separate Python process.

The saved linear baseline model was loaded without retraining. The pipeline generated 18 predicted edges from 26 development candidate pairs. After graph validation, 16 edges were accepted and 2 were rejected.

TRACE001 returned ChaSTE with both source passages. D14_T007 returned Elemental composition using an alternative valid path. D14_T002 returned insufficient evidence because the required second edge was removed.

All three records were executed successfully with exit code 0 and no runtime errors.

I also verified that all 21 fitted and supporting assets remained unchanged after execution.

## Task 3 – Expected and Observed Output Comparison

I compared the observed responses with the previously saved expected results.

TRACE001 matched the complete historical expected response. The remaining two records satisfied their regression expectations.

I verified the returned evidence against the original saved fact cards. All four evidence records matched their corresponding passages, card IDs and source URLs.

I executed the pipeline again in another fresh Python process to check reproducibility. Both executions produced identical JSON records and SHA-256 fingerprints.

No unexpected output differences were identified, so no corrective changes to the existing graph were required.

### Results

| Metric | Result |
|---|---|
| Replay validation | 3/3 (100%) |
| Historical exact output match | 1/1 |
| Regression contract comparison | 2/2 |
| Complete two-hop coverage | 2/3 (66.67%) |
| Expected-supported coverage | 2/2 (100%) |
| Source evidence traceability | 4/4 |
| Unsafe acceptances | 0 |
| Unnecessary deferrals | 0 |
| Deterministic replay | PASS |

### Understanding the Coverage Metric

The overall two-hop coverage was 66.67% because one of the three selected records intentionally contained a missing second edge.

The pipeline correctly returned insufficient evidence for that record instead of producing an unsupported answer.

Both records that were expected to return supported answers produced complete two-hop evidence. Therefore, the coverage among expected-supported records was 100%.

These results represent controlled replay performance and should not be considered unseen test accuracy.

## Task 4 – Week 3 Checkpoint

I recorded the exact implementation revision and prepared an inventory of the checkpoint artifacts.

I generated the Week 3 manifest containing the selected model, runtime versions, execution command, replay inputs, observed outputs, metrics and remaining limitations.

I also verified the sealed query file and sealed model partition using their original SHA-256 fingerprints.

The sealed test records were not evaluated or used for model tuning.

Finally, I prepared the Day 16 handoff with the information required to reproduce and demonstrate the existing pipeline.

## Challenges Faced

During sealed test integrity verification, the script could not locate the sealed model partition because it was searching only inside the project repository.

I checked the original sealed manifest and identified that the file was stored in the external Day 9 folder.

I corrected the file path and verified both sealed files against their original fingerprints. The checksums matched successfully.

No changes were made to the sealed files.

## Open Limitations

- The development dataset contains a limited number of candidate relation pairs.
- Source traceability does not always guarantee semantic relation correctness.
- The inference pipeline currently requires structured entity IDs.
- Replay validation uses only three selected records.
- The sealed test set remains unevaluated.
- Lexical and dense retrieval integration requires further end-to-end evaluation.
- The sealed model partition does not contain carries examples.
- Complete two-hop evaluation is unavailable for the current sealed partition.
- The original candidate-pair dataset contains held-out annotations.

## What I Learned

Today's task helped me understand the importance of reproducibility in an AI pipeline.

A pipeline should not depend only on previously loaded notebook variables. It should be able to reload its saved artifacts and produce consistent results in a fresh process.

I also understood how to compare expected and observed outputs, verify file integrity using SHA-256 fingerprints and prepare a reliable checkpoint for future development.

The missing-edge case helped me understand that returning insufficient evidence is the correct behaviour when a complete answer cannot be supported.

## Conclusion

All four assigned tasks were completed successfully.

The integrated inference pipeline produced the expected responses, preserved the original graph and fitted assets, and demonstrated deterministic replay.

The Week 3 checkpoint and Day 16 handoff were prepared successfully, while maintaining sealed test protection.
