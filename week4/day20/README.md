# Day 20 — Demonstrate and Submit

## Project Details

- **Project ID:** P03
- **Project Title:** Space Mission Knowledge Graph
- **Intern:** Arunadevi M
- **Date:** 18/12/2026
- **Final Candidate:** P03_D18_final_v1
- **Release Tag:** P03-v1.0.0

## Objective

The objective of Day 20 was to verify the final release candidate against the original acceptance criteria, demonstrate normal and difficult reasoning cases, validate project execution from a fresh folder, and prepare the final project archive and submission record.

## Task 1 — Acceptance Criteria Verification

- Reviewed the original Day 6 acceptance cases.
- Verified the expected behaviour of the final inference pipeline.
- Tested supported two-hop reasoning, unavailable information and invalid relationship direction.
- Successfully verified all three acceptance cases at the backend level.
- Documented limitations in handling the original natural-language question formats.
- Generated the acceptance evidence matrix and task summary.

**Result:** Completed with documented limitations.

## Task 2 — Final Demonstration

Executed the final release candidate using two demonstration scenarios.

| Scenario | Expected Answer | Observed Answer | Result |
|---|---|---|---|
| Normal two-hop reasoning | ChaSTE | ChaSTE | PASS |
| Missing second edge | Insufficient evidence | Insufficient evidence | PASS |

The normal demonstration returned both source passages with evidence IDs SENT005 and SENT001.

For the difficult demonstration, the measurement edge BE002 was removed from a temporary graph copy. The system correctly returned insufficient evidence without modifying the original graph.

- Demonstration validation: 10/10 PASS
- Exact output agreement: True
- Execution time: 2.64 seconds
- Complete two-hop development answers: 4/4 (100%)

**Result:** PASS.

## Task 3 — Fresh Folder Replay

- Created a temporary release archive from the committed project revision.
- Extracted the archive into an independent folder.
- Verified the availability of required source files, model assets and configuration files.
- Executed the documented standalone inference command.
- Compared the observed results with the expected demonstration outputs.
- Verified the SHA256 checksums of all frozen assets.

| Verification | Result |
|---|---|
| Archive creation | PASS |
| Required files | 14/14 |
| Fresh folder execution | PASS |
| Demonstration agreement | 2/2 |
| Frozen asset integrity | 24/24 |
| Execution time | 2.81 seconds |
| Packaging errors | None observed |

**Result:** PASS.

## Task 4 — Final Release and Submission Preparation

- Verified the completion of the previous three tasks.
- Confirmed the availability of all 33 required release files.
- Generated final release documentation.
- Created the final project ZIP from the committed release revision.
- Verified archive integrity, required files and frozen asset checksums.
- Successfully replayed both demonstration scenarios from the final archive.
- Created and pushed the release tag.
- Generated the final submission record and task summary.
- Pushed the final release archive and verification evidence to GitHub.

### Release Details

| Parameter | Value |
|---|---|
| Candidate | P03_D18_final_v1 |
| Selected model | Linear baseline |
| Selected setting | B - Improved |
| Release tag | P03-v1.0.0 |
| Release revision | 11f0de398c9164e569c18f999a8a54020c87246d |
| Final evidence commit | ceabe7f |
| Archive size | 2.63 MB |
| Archive entries | 358 |
| Archive integrity | PASS |
| Final archive replay | PASS |

**Final archive:** `P03_Space_Mission_Knowledge_Graph_Final_Release.zip`

**Result:** Verified and ready for submission.

## Additional UI Verification

The UI backend smoke tests were executed after final release preparation.

- Correct instrument and observable identification verified.
- Two-hop question answering verified.
- Insufficient evidence handling verified.
- Unsupported question rejection verified.
- Final candidate B and semantic validation confirmed.
- Final UI graph contains 15 accepted edges.

**UI backend smoke test result: 12/12 PASS.**

No additional UI code changes were required based on the smoke test results.

## Final Project Performance

| Metric | Result |
|---|---|
| Development relation accuracy | 26/26 (100%) |
| Development macro F1 | 1.0000 |
| Sealed relation accuracy | 21/21 (100%) |
| Sealed macro F1 | 0.6667 |
| Complete two-hop development answers | 4/4 (100%) |
| Missing-edge regression | 6/6 PASS |
| Demonstration validation | 10/10 PASS |
| Frozen asset integrity | 24/24 PASS |
| Final archive replay | 2/2 PASS |
| UI backend smoke tests | 12/12 PASS |

## Generated Output Files

### Task 1

- `day20_acceptance_evidence.csv`
- `day20_acceptance_details.json`
- `day20_task1_summary.json`

### Task 2

- `day20_demo_output.json`
- `day20_demo_validation.csv`
- `day20_task2_summary.json`

### Task 3

- `day20_package_checks.csv`
- `day20_fresh_comparison.csv`
- `day20_fresh_integrity.csv`
- `day20_fresh_observed.json`
- `day20_fresh_run_log.md`
- `day20_task3_summary.json`

### Task 4

- `day20_final_file_checks.csv`
- `day20_release_preparation.json`
- `day20_final_release_notes.md`
- `day20_final_replay_observed.json`
- `day20_submission_record.md`
- `day20_task4_summary.json`
- `P03_Space_Mission_Knowledge_Graph_Final_Release.zip`

## Execution Command

From the project root:

```bash
python Output/run_day19_release.py --input Output/day19_sample_input.json --output Output/day19_observed_output.json
```

### Launch the UI

```bash
python -m pip install -r requirements-ui.txt
python -m streamlit run app.py
```

### UI Backend Verification

```bash
python ui_smoke_test.py
```

## Limitations

- Natural-language question support is restricted to predefined patterns.
- Original Day 6 questions require structured input or backend validation.
- The annotated mission dataset is limited.
- Semantic validation uses heuristic rules.
- The sealed relation partition contains no carries examples.
- Complete sealed two-hop evaluation is unavailable.
- Unsupported sealed retrieval rejection was not evaluated.
- UI execution and retrieval-index rebuilding were outside the clean replay scope.
- Source redistribution permissions remain unverified.

## Conclusion

All four technical tasks were completed successfully. The final project archive reproduced the expected demonstration results without model retraining or changes to the frozen candidate. The release tag, archive and supporting evidence were pushed to the project-implementation branch.

The project is verified and ready for final submission. Actual submission confirmation remains pending.
