# Day 19 – Package and Rehearse

## Project Details

- **Project ID:** P03
- **Project Title:** Space Mission Knowledge Graph
- **Name:** Arunadevi M
- **Date:** 17/12/2026
- **Week:** 4
- **Selected Model:** Linear Baseline with Graph Reasoning and Semantic Validation
- **Candidate ID:** P03_D18_final_v1
- **Selected Setting:** B – Improved

## Objective

Package the frozen final candidate, document the required code, dependencies and model assets, verify the reproducibility of the standalone inference pipeline in a clean Python environment and prepare the release candidate for the Day 20 demonstration.

## Tasks Completed

### Task 1 – Release Inventory

- Reviewed the existing project implementation and frozen candidate configuration.
- Inventoried code, dependencies, model assets, permitted data references, licenses and execution commands.
- Generated 90 release inventory records.
- Verified all 24 frozen candidate asset fingerprints using SHA-256.
- Reviewed source attribution and documented licensing and redistribution limitations.
- Generated the release inventory and Task 1 summary.

### Task 2 – README and Model Card

- Created a dedicated release README containing installation instructions, execution commands, expected outputs and final evaluation metrics.
- Created a model card documenting the selected model, intended use, evaluation results and known limitations.
- Prepared a supported two-hop demonstration scenario and a missing second-edge scenario.
- Created a reusable standalone inference script using the frozen final pipeline.
- Successfully passed all 10 demonstration validation checks.
- Executed both demonstration scenarios in a separate Python process.
- Verified that both observed outputs exactly matched the saved expected outputs.

### Task 3 – Clean Environment Rehearsal

- Created a fresh Python 3.11.9 virtual environment without access to existing system site packages.
- Installed the required dependencies using `requirements.txt`.
- Verified dependency compatibility using `pip check`.
- Executed the packaged standalone inference pipeline in the clean environment.
- Successfully reproduced both demonstration scenarios, including their source evidence.
- Verified exact agreement between the expected and observed outputs.
- Saved the installed dependency versions for reproducibility.
- Verified all 24 frozen candidate asset fingerprints after execution.
- Generated the clean-run log, comparison results and Task 3 summary.

### Task 4 – Release Candidate and Demonstration Preparation

- Updated the release README and model card with the clean-environment rehearsal results.
- Documented 16 known limitations covering evaluation, model reasoning, deployment and reproducibility.
- Prepared a short demonstration script for Day 20.
- Created the final release candidate document.
- Documented the execution command, demonstration record IDs, observed results and their interpretation.
- Explained the denominator used to calculate the fraction of answers with two supported hops.
- Completed the Day 19 run log.
- Successfully verified all 19 required submission files.
- Generated the submission manifest and final Day 19 summary.

## Results

| **Metric** | **Result** |
| --- | --- |
| Release inventory records | 90 |
| Frozen candidate assets verified | 24/24 |
| Demonstration validation checks passed | 10/10 |
| Standalone replay scenarios | 2/2 |
| Clean environment Python version | 3.11.9 |
| Clean environment creation | PASS |
| Dependency installation | PASS |
| Dependency compatibility | PASS |
| Installation duration | 294.47 seconds |
| Inference execution duration | 1.82 seconds |
| Inference process exit code | 0 |
| Expected demonstration scenarios | 2 |
| Observed demonstration scenarios | 2 |
| Exact output matches | 2/2 |
| Complete output agreement | 100% |
| Post-replay frozen asset integrity | 24/24 |
| Complete two-hop development answers | 4/4 |
| Known limitations documented | 16 |
| Required submission files | 19 |
| Verified submission files | 19 |
| Missing submission files | 0 |
| Model retraining | None |
| Frozen candidate modification | None |
| Sealed test reevaluation | None |

## Demonstration Results

| **Record ID** | **Scenario** | **Expected Answer** | **Observed Answer** | **Result** |
| --- | --- | --- | --- | --- |
| D19_DEMO001 | Supported two-hop reasoning | ChaSTE | ChaSTE | PASS |
| D19_DEMO002 | Missing second edge | Insufficient evidence | Insufficient evidence | PASS |

### Supported Two-Hop Reasoning

**Question:** Which instrument on Vikram measures lunar temperature?

**Reasoning path:**

Vikram → carries → ChaSTE → measures → Lunar temperature

- **Observed answer:** ChaSTE
- **Observed status:** `supported_candidate`
- **Edge IDs:** BE008, BE002
- **Evidence IDs:** SENT005, SENT001

Both graph relationships and their corresponding source passages were successfully preserved in the generated output.

### Missing Second-Edge Handling

- **Removed edge:** BE002
- **Observed answer:** Insufficient evidence
- **Observed status:** `insufficient_evidence`

The pipeline correctly rejected the unsupported answer when the required measurement relationship was unavailable and no valid alternative path existed.

The original graph remained unchanged.

## Execution Command

From the project repository root:

```bash
python Output/run_day19_release.py --input Output/day19_sample_input.json --output Output/day19_observed_output.json
```

The generated output can be compared with `Output/day19_expected_output.json` to verify reproducibility.

## Two-Hop Answer Coverage

The fraction of answers with two supported hops is calculated by dividing the number of complete supported two-hop answers by the total number of registered two-hop development questions.

**Complete supported answers / Total registered two-hop development questions = 4/4 = 100%.**

The denominator includes unanswered questions and is independent of the number of relation pairs or retrieval queries.

Complete sealed two-hop evaluation remains unavailable.

## Generated Artifacts

| **File** | **Description** |
| --- | --- |
| `Output/day19_release_inventory.csv` | Inventory of code, dependencies, model assets and data references |
| `Output/day19_task1_summary.json` | Release inventory summary |
| `Output/model_card.md` | Model documentation, evaluation results and limitations |
| `Output/day19_release_README.md` | Release setup and execution instructions |
| `Output/day19_sample_input.json` | Sample demonstration inputs |
| `Output/day19_expected_output.json` | Saved expected demonstration outputs |
| `Output/day19_demo_validation.csv` | Demonstration validation results |
| `Output/run_day19_release.py` | Reusable standalone inference script |
| `Output/day19_task2_summary.json` | Release documentation and replay summary |
| `Output/day19_clean_observed_output.json` | Clean-environment inference outputs |
| `Output/day19_clean_comparison.csv` | Expected and observed output comparison |
| `Output/day19_clean_requirements.txt` | Installed clean-environment dependency versions |
| `Output/day19_post_replay_integrity.csv` | Post-replay frozen asset verification |
| `Output/day19_clean_run_log.md` | Clean-environment rehearsal log |
| `Output/day19_task3_summary.json` | Clean-environment verification summary |
| `Output/day19_known_limitations.md` | Documented limitations and future improvements |
| `Output/day20_demo_script.md` | Day 20 demonstration instructions |
| `Output/release_candidate.md` | Final release candidate documentation |
| `Output/day19_run_log.md` | Completed Day 19 run log |
| `Output/day19_submission_manifest.csv` | Submission file verification and fingerprints |
| `Output/day19_final_summary.json` | Final Day 19 completion summary |
| `Practice/day19_workbook.ipynb` | Completed practice and implementation notebook |

## Conclusion

The frozen ASTRA-KG final candidate was successfully packaged and documented for the Day 20 demonstration.

The standalone inference pipeline was installed and executed in a fresh Python 3.11.9 virtual environment using the documented dependencies.

Both demonstration scenarios reproduced their saved expected outputs exactly, confirming supported two-hop reasoning and safe handling of a missing second edge.

All 24 frozen candidate assets remained unchanged after execution, and all 19 required submission files were successfully verified.

No model retraining, frozen candidate modification or sealed test reevaluation was performed.

The clean-environment rehearsal was limited to standalone inference using the existing repository and saved assets. The optional Streamlit UI and retrieval-index rebuilding were not included in the rehearsal. Source redistribution permissions remain unverified.

The final standalone release candidate is ready for the Day 20 demonstration.

## Status

- All four technical tasks completed.
- Release inventory: COMPLETED WITH LIMITATIONS
- README and model card: COMPLETED
- Demonstration validation: PASS
- Standalone inference replay: PASS
- Clean environment creation: PASS
- Dependency installation: PASS
- Dependency compatibility: PASS
- Clean-environment inference: PASS
- Expected and observed output comparison: PASS
- Frozen candidate integrity: PASS
- Final submission verification: PASS
- Day 19 run log: COMPLETED
- Day 20 demonstration script: COMPLETED
- Release status: READY FOR DAY 20 DEMONSTRATION
- Pending assigned technical tasks: None.
