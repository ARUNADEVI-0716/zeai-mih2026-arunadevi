# Day 20 — Demonstrate and Submit

**Date:** 18/12/2026

**Project:** P03 — Space Mission Knowledge Graph

**Candidate:** P03_D18_final_v1

## Objective

To verify the final candidate against the original acceptance criteria, demonstrate normal and difficult reasoning cases, verify the packaged project in a fresh folder and prepare the final project release for submission.

## Task 1 — Acceptance Criteria Verification

I reviewed the original Day 6 acceptance cases and verified whether the final candidate satisfied the initial project requirements.

I tested three acceptance cases involving supported two-hop reasoning, unavailable information and invalid relationship direction.

All three backend acceptance checks passed. However, the original natural-language question formats were not directly supported by the question parser.

I used structured inputs and graph-level validation to verify the corresponding requirements and documented the limitations.

I also generated the acceptance evidence matrix, detailed results and task summary.

**Result:** Completed with documented limitations.

## Task 2 — Final Demonstration

I executed the final inference pipeline using two demonstration scenarios:

- A normal two-hop question that returns ChaSTE with both source passages.
- A difficult scenario where the second relationship is removed and the system returns insufficient evidence.

For the normal scenario, the system identified both graph relationships and returned the supporting evidence with sentence IDs SENT005 and SENT001.

For the difficult scenario, I removed the measurement edge BE002 from a temporary graph copy without modifying the original graph.

The system correctly returned insufficient evidence because the required second relationship was unavailable.

Both demonstration scenarios completed successfully in 2.64 seconds. All 10 validation checks passed, and the observed outputs exactly matched the saved expected outputs.

I also verified the complete two-hop answer fraction using all four registered two-hop development questions.

**Result:** PASS — 10/10 demonstration validation checks and 4/4 complete two-hop development answers.

## Task 3 — Fresh Folder Replay

I created a temporary ZIP archive from the committed project revision and extracted it into a separate folder.

I verified that all 14 required execution files were available in the extracted folder.

I executed the documented standalone inference command using the existing Python environment.

Both demonstration scenarios completed successfully in 2.81 seconds, and the observed outputs exactly matched the expected outputs.

I also verified the SHA-256 fingerprints of all 24 frozen assets to ensure that their contents remained unchanged after packaging and execution.

No packaging errors were observed.

**Result:** PASS — 14/14 required files, 2/2 exact output matches and 24/24 frozen asset integrity checks.

## Task 4 — Final Release and Submission Preparation

I verified the completion of the previous three tasks and confirmed that all 33 required release files were available.

I prepared the final release documentation and created the project ZIP from the committed Git revision.

I verified the archive for missing files, corrupted files, revision consistency and frozen asset integrity.

The final archive contained 358 entries and had a size of approximately 2.63 MB.

I extracted the final archive into another fresh folder and executed both demonstration scenarios again. Both observed outputs exactly matched the expected outputs.

I created the release tag P03-v1.0.0 and verified that it pointed to the exact revision used to generate the final archive.

I also generated the submission record, final replay evidence and task summary.

The final project archive, release tag and supporting evidence were successfully pushed to GitHub.

**Result:** PASS — Final release verified and ready for submission.

## Final Demonstration Results

| **Record ID** | **Expected Answer** | **Observed Answer** | **Result** |
|---|---|---|---|
| D19_DEMO001 | ChaSTE | ChaSTE | PASS |
| D19_DEMO002 | Insufficient evidence | Insufficient evidence | PASS |

The first scenario demonstrates that a supported two-hop answer requires both graph relationships and their corresponding source passages.

The second scenario demonstrates that the system safely rejects an answer when the required second relationship is missing and no valid alternative path is available.

The complete two-hop answer fraction was calculated using all four registered two-hop development questions as the denominator.

**Complete two-hop answer fraction:** 4/4 = 100%.

## Additional UI Verification

I executed the UI backend smoke tests to verify that the user interface was connected to the final improved inference pipeline.

The tests covered supported questions, two-hop reasoning, missing evidence, unsupported questions and semantic validation.

I also confirmed that the final candidate B was selected, semantic validation was enabled and the final UI graph contained 15 accepted edges.

All 12 UI backend smoke tests passed.

**Result:** PASS — 12/12 UI backend smoke tests.

## Technical Understanding

Today's tasks helped me understand the importance of acceptance testing, final demonstration, project portability, version control and release verification.

I understood that achieving good model performance alone does not guarantee that all the original project requirements are satisfied. It is necessary to verify each acceptance case and document any limitations that remain in the final implementation.

I also understood that a two-hop answer requires both relationships to be available with sufficient supporting evidence. If one of the required relationships is missing, the system should return insufficient evidence instead of generating an unsupported answer.

While calculating the two-hop answer fraction, I understood why the denominator should include all registered evaluation questions rather than only the successfully answered questions.

Creating a ZIP archive and executing the project from a separate folder helped me understand how to verify that the packaged implementation does not depend on files located in the original project folder.

I also learned how Git revisions, release tags and SHA-256 fingerprints can be used to identify a specific project version and verify that its contents remain unchanged.

Finally, I understood the importance of providing proper documentation, execution instructions, demonstration evidence and known limitations so that another person can reproduce and evaluate the project without retraining the model.

## Known Limitations

- Natural-language question support is restricted to predefined patterns.
- Original Day 6 question formats require structured input or backend validation.
- Limited development and sealed evaluation datasets.
- No carries examples in the sealed partition.
- Complete sealed two-hop evaluation is unavailable.
- Unsupported sealed retrieval rejection was not evaluated.
- Semantic validation uses heuristic rules.
- Complete visual UI validation and retrieval-index rebuilding were not verified during the clean replay.
- Source redistribution permissions remain unverified.

## Final Conclusion

All four assigned technical tasks were completed successfully.

The final Space Mission Knowledge Graph candidate was verified against the original acceptance criteria, demonstrated using normal and difficult scenarios, and successfully executed from both a fresh folder and the final project archive.

Both demonstration scenarios reproduced their expected outputs exactly, and all 24 frozen assets remained unchanged.

The UI backend also passed all 12 smoke tests.

No model retraining, frozen candidate modification or sealed test reevaluation was performed.

The final project archive, release tag and supporting evidence were successfully pushed to GitHub.

The project is verified and ready for final submission. Actual submission confirmation remains pending.
