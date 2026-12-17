# Day 19 — Package and Rehearse

**Date:** 17/12/2026

**Project:** P03 — Space Mission Knowledge Graph

**Candidate:** P03_D18_final_v1

## Objective

To package the final frozen candidate, verify that the existing implementation can run in a fresh Python environment and prepare the project for the final demonstration.

## Task 1 — Release Inventory

I reviewed the existing project files, saved model assets, dependencies, data references and execution commands required to reproduce the final candidate.

I generated 90 release inventory records and verified the integrity of all 24 frozen assets using SHA-256 fingerprints.

I also documented source attribution and the remaining licensing and redistribution limitations.

**Result:** Inventory completed with documented limitations.

## Task 2 — README and Model Card

I created a release README and model card containing installation instructions, model details, sample inputs, expected outputs, final evaluation metrics and known limitations.

I prepared two demonstration scenarios:

- A supported two-hop question that returns ChaSTE with both source passages.
- A missing second-edge scenario that returns insufficient evidence.

I created a reusable standalone inference script and executed both scenarios in a separate Python process.

All 10 demonstration validation checks passed, and both observed outputs exactly matched the saved expected outputs.

**Result:** PASS.

## Task 3 — Clean Environment Rehearsal

I created a fresh Python 3.11.9 virtual environment without access to the existing environment's installed packages.

I installed the dependencies using requirements.txt and verified that there were no broken requirements.

The installation took 294.47 seconds.

I executed the packaged inference pipeline using the new environment. Both demonstration scenarios completed successfully in 1.82 seconds.

Although Pandas and JupyterLab were installed with newer compatible versions, the observed inference outputs exactly matched the saved expected outputs.

I also verified all 24 frozen asset fingerprints after execution.

**Result:** PASS — 2/2 exact output matches and 24/24 frozen asset integrity checks.

## Task 4 — Release Candidate

I updated the release documentation with the clean-environment rehearsal results, documented 16 known limitations and prepared a short demonstration script for Day 20.

I created the release candidate document, completed the run log and generated the submission manifest.

All 19 required submission files were available and successfully verified.

**Result:** PASS.

## Final Demonstration Results

| Record ID | Expected Answer | Observed Answer | Result |
|---|---|---|---|
| D19_DEMO001 | ChaSTE | ChaSTE | PASS |
| D19_DEMO002 | Insufficient evidence | Insufficient evidence | PASS |

The first scenario demonstrates that both graph relationships and their corresponding source passages are required to support a two-hop answer.

The second scenario demonstrates that the system safely rejects an answer when the required second relationship is missing and no valid alternative path is available.

## Technical Understanding

Today's tasks helped me understand the importance of reproducibility, dependency management, release packaging and model documentation.

A model working in its original development environment does not automatically guarantee that it will work in another environment. Creating a fresh virtual environment and installing the documented dependencies allowed me to verify that the packaged inference pipeline could execute independently of the original environment.

I also understood how saved expected outputs and asset fingerprints can be used to verify reproducibility without retraining the model or modifying the frozen implementation.

## Known Limitations

- Limited development and sealed evaluation datasets.
- No carries examples in the sealed partition.
- Complete sealed two-hop evaluation is unavailable.
- Unsupported sealed retrieval rejection was not evaluated.
- Semantic validation uses clause-level heuristics.
- Optional UI equivalence and retrieval-index rebuilding were not verified during the clean-environment rehearsal.
- Source redistribution permissions remain unverified.

## Final Conclusion

All four assigned tasks were completed successfully.

The final standalone ASTRA-KG inference pipeline was packaged, documented and verified in a fresh Python environment.

Both demonstration scenarios reproduced their expected outputs exactly. All frozen assets remained unchanged, and no model retraining or sealed test reevaluation was performed.

The release candidate is ready for the Day 20 demonstration.
