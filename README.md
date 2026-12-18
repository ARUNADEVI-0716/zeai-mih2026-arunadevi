# Space Mission Knowledge Graph

## Project Objective

Build a source-backed knowledge graph that answers questions
about what a spacecraft carries and what an instrument measures,
with traceable evidence for each relationship.

## Current Implementation

### Day 6 - Graph Scope and Relation Labels

- Defined graph schema and directed relationships.
- Defined two-hop graph traversal and acceptance cases.
- Prepared source inventory and project scope.

### Day 7 - Data Ingestion

- Collected data across five mission families.
- Prepared 40 source-linked fact cards.
- Annotated 120 candidate relation pairs.
- Validated data structure and source attribution.
- Developed a reusable parser and reproducibility checks.

### Day 8 - Features and Evidence Preparation

- Created an alias dictionary for entity names and abbreviations.
- Identified contextual entity mentions in source sentences.
- Extracted entity positions and verified evidence offsets.
- Generated features for all 120 candidate relation pairs.
- Prepared entity types, entity order, character distance,
  lexical distance and intervening text features.
- Created a source-linked evidence map.
- Recorded feature definitions and dataset fingerprints.

### Day 9 - Graph Data Splits and Search Indexes

- Created mission-family-based training, development and
  sealed test partitions.
- Prepared 12 development queries and 12 sealed test queries.
- Built a TF-IDF lexical search index.
- Built a dense search index using all-MiniLM-L6-v2.
- Excluded gold relation labels from indexed text.
- Generated aligned source-ID manifests for both indexes.
- Evaluated top-three retrieval results and two-hop evidence.
- Reviewed retrieval near misses and potential data leakage.
- Verified feature independence by removing gold relation
  labels and rebuilding all 120 feature rows.
- Protected sealed evaluation files using Git ignore rules.
- Created split_index.json and sealed_manifest.json.
- Independently reproduced dataset splits and search indexes.

### Day 10 - Baseline Relation Extraction

- Reused frozen mission-family training and development splits.
- Prepared 73 training and 26 development candidate pairs.
- Implemented training-fitted categorical and numerical encoding.
- Created binary bag-of-words features using training vocabulary.
- Generated 61 encoded features for relation classification.
- Implemented a majority-class reference rule.
- Trained a NumPy-based linear relation classifier.
- Evaluated accuracy, macro F1 and relation-wise performance.
- Generated 18 source-traceable baseline graph edge records.
- Evaluated exact directed graph triples.
- Saved model weights, preprocessing and feature order.
- Verified three-ID replay and full development reproducibility.
- Prepared Day 11 handoff artifacts.

### Day 11 - Neural Relation Scoring

- Replayed the saved Day 10 linear baseline.
- Preserved the frozen dataset splits and preprocessing.
- Trained a neural MLP with architecture 61 -> 16 -> 3.
- Used the same 73 training and 26 development examples.
- Compared linear and neural models using identical development IDs.
- Generated relation-wise metrics and confusion matrices.
- Analysed prediction disagreements and shared errors.
- Saved neural model weights and training history.
- Implemented a reusable NumPy-based neural model loader.
- Reproduced all 26 development predictions without retraining.
- Generated 17 source-traceable neural graph edge records.
- Verified subject and object evidence spans.
- Evaluated exact directed graph triples.
- Prepared Day 12 handoff artifacts.

### Day 12 - Build the Second Component

- Analysed Day 11 relation prediction errors.
- Defined entity type and directed relationship validation rules.
- Implemented typed adjacency lists for both models.
- Validated source records and mission-family consistency.
- Implemented evidence-backed two-hop graph reasoning.
- Added insufficient-evidence handling for missing relationships.
- Compared component-enabled and disabled configurations.
- Evaluated 26 development relation pairs.
- Evaluated four structured two-hop development questions.
- Selected the linear model with typed graph reasoning.
- Created a reusable standalone execution script.
- Verified byte-for-byte output reproducibility.
- Documented remaining semantic errors and limitations.

### Day 13 - Integrate Project Inference

- Defined the inference input and output contract.
- Implemented required field validation and stable record IDs.
- Reused the saved linear model and training-fitted preprocessing.
- Reproduced predictions for all 26 development candidate pairs.
- Integrated model predictions with typed graph reasoning.
- Accepted 16 graph relationships and rejected two invalid relationships.
- Implemented structured two-hop inference with source passages.
- Created a standalone inference entry point.
- Tested valid inputs, missing fields and missing graph relationships.
- Recorded 21 execution trace entries across seven pipeline stages.
- Verified insufficient-evidence handling without modifying the original graph.
- Saved example inputs and expected outputs in examples.jsonl.
- Reproduced all three example responses through standalone execution.
- Recorded implementation fingerprints and execution commands.
- Verified previous artifact and sealed test integrity.

### Day 14 - Test Failure Handling

- Identified failure scenarios involving missing graph relationships
  and missing source evidence.
- Implemented an evidence guard to validate graph paths and source
  information before returning answers.
- Added safe failure handling and structured failure logging.
- Tested normal, borderline, missing-evidence, and invalid-input cases.
- Preserved valid alternative paths when other paths contained
  incomplete evidence.
- Passed all 9 controlled evaluation cases.
- Maintained evidence coverage for all 4 structured development questions.
- Recorded zero unnecessary deferrals across the 4 development questions.
- Created reusable regression cases and a standalone replay script.
- Verified deterministic regression results and sealed test integrity.

### Day 15 - Checkpoint the Working Pipeline

- Inventoried 21 fitted and supporting assets with SHA-256 fingerprints.
- Selected three representative replay records covering normal reasoning, alternative path recovery and missing-second-edge handling.
- Executed the integrated inference pipeline in a fresh Python process using saved artifacts.
- Verified all three replay records against their expected results.
- Validated all four returned source evidence records.
- Achieved 100% replay validation and 100% coverage among expected-supported records.
- Recorded overall complete two-hop coverage of 66.67% across three replay inputs, including one intentionally unsupported case.
- Confirmed deterministic replay through identical JSON outputs and SHA-256 fingerprints.
- Verified original graph preservation and fitted asset integrity.
- Verified sealed query and model partition integrity without performing sealed test evaluation.
- Froze the Week 3 implementation revision and generated the checkpoint manifest.
- Documented open limitations and prepared the Day 16 handoff.

### Day 16 - Benchmark and Diagnose

- Locked the original Day 10 evaluation metrics, denominators and development cohort.
- Verified record alignment across all 26 development candidate pairs.
- Verified frozen checkpoint integrity and input fingerprints.
- Reproduced the original linear baseline predictions and metrics.
- Compared the linear baseline, neural model and frozen Day 15 candidate.
- Achieved 96.15% relation accuracy and 96.66% macro F1 with the frozen candidate.
- Evaluated complete supported two-hop answers across four structured development questions.
- Performed group-wise evaluation and paired prediction analysis.
- Corrected two incorrect predictions through existing graph validation without introducing new errors.
- Identified P104 as the highest-priority remaining semantic relation failure.
- Traced the failure to the original source passage, model predictions and graph decision logic.
- Generated benchmark.csv, group counts and detailed failure notes.
- Reproduced all three frozen demonstration responses in a fresh Python process.
- Verified sealed query and model partition integrity.
- Successfully executed the complete notebook in a fresh Jupyter kernel.
- Passed all 53 validation checks across the four assigned tasks.
- Preserved the frozen model and decision logic without retraining or modification.
- Prepared the Day 17 handoff.

### Day 17 - Stress-test One Weakness

- Loaded and verified the frozen Day 16 candidate.
- Selected missing second-hop relationships as the assigned stress condition.
- Defined six paired stress cases covering four structured development questions.
- Reproduced all four original development responses.
- Removed selected measures relationships from temporary graph copies.
- Compared original and disturbed decisions, answers and evidence paths.
- Successfully passed all six controlled stress cases.
- Recorded four necessary decision changes and zero unnecessary reviews.
- Preserved both supported answers when alternative evidence paths remained available.
- Implemented a reusable missing-second-edge transformation module.
- Prepared a correction proposal with measurable success conditions.
- Documented the remaining P104 semantic relation weakness.
- Verified original graph preservation and frozen artifact integrity.
- Verified the original sealed query checksum without performing sealed evaluation.
- Successfully executed the complete notebook in a fresh Jupyter kernel.
- Preserved the frozen model and inference logic without retraining or modification.

### Day 18 - Select and Evaluate the Final Model

- Reviewed the Day 17 correction proposal and remaining semantic relation error.
- Selected relation-aware clause-level semantic validation.
- Implemented a reusable semantic validation module for `measures` relationships.
- Compared the original and improved pipelines using the same 26 development candidate pairs.
- Corrected the remaining P104 semantic relation error without introducing new errors.
- Improved development relation accuracy from 96.15% to 100%.
- Preserved all four complete supported two-hop development answers.
- Successfully passed all six missing-second-edge stress regression cases.
- Selected the improved linear model with typed graph reasoning, evidence validation and semantic validation.
- Froze the final candidate configuration and recorded 24 asset fingerprints.
- Evaluated the frozen candidate using the original 21 sealed relation pairs.
- Achieved 100% sealed relation accuracy and 100% weighted F1.
- Reproduced all eight reference development dense retrieval rankings.
- Evaluated the existing dense retrieval method separately using sealed queries.
- Achieved 100% Hit@3 for all eight answerable sealed queries.
- Generated final evaluation metrics, classification reports and the final summary.
- Verified frozen candidate, sealed data and retrieval index integrity.
- Successfully verified all 12 final deliverables.
- Preserved the frozen candidate without model retraining or post-evaluation tuning.

### Day 19 - Package and Rehearse

- Inventoried code, dependencies, model assets, data references, licenses and execution commands.
- Generated 90 release inventory records.
- Verified all 24 frozen candidate asset fingerprints.
- Created a dedicated release README and model card.
- Prepared supported two-hop and missing-second-edge demonstration scenarios.
- Implemented a reusable standalone release inference script.
- Successfully passed all 10 demonstration validation checks.
- Created a fresh Python 3.11.9 virtual environment.
- Installed and verified the required project dependencies.
- Reproduced both demonstration outputs exactly in the clean environment.
- Verified all 24 frozen candidate assets after execution.
- Documented 16 known limitations.
- Created the final release candidate and Day 20 demonstration script.
- Successfully verified all 19 required submission files.
- Preserved the frozen candidate without model retraining or sealed test reevaluation.

### Day 20 - Demonstrate and Submit

- Reviewed the original Day 6 acceptance criteria.
- Verified all three acceptance cases at the backend level.
- Documented limitations in the original natural-language question formats.
- Demonstrated supported two-hop reasoning with both source passages.
- Demonstrated safe rejection when the required second relationship was unavailable.
- Successfully passed all 10 demonstration validation checks.
- Verified complete supported answers for all four registered two-hop development questions.
- Created a temporary project archive and executed the inference pipeline from a fresh folder.
- Verified all 14 required execution files.
- Reproduced both demonstration outputs exactly.
- Verified all 24 frozen candidate asset fingerprints.
- Successfully verified all 33 required final release files.
- Created and validated the final project ZIP archive.
- Reproduced both demonstration outputs from the final archive.
- Created and pushed the release tag P03-v1.0.0.
- Generated the final submission record and release verification evidence.
- Successfully passed all 12 additional UI backend smoke tests.
- Preserved the frozen candidate without model retraining or sealed test reevaluation.
- Completed final release preparation and pushed the supporting artifacts to GitHub.
- Prepared the verified project archive for final submission.

### Interactive User Interface — ASTRA-KG

An interactive Streamlit application provides a user-friendly interface for the Space Mission Knowledge Graph.

The application is integrated with the frozen final inference candidate `P03_D18_final_v1` (Setting B - Improved).

#### Features

- Natural language question input.
- Automatic conversion of questions into structured JSON records.
- Integration with the trained linear baseline model.
- Typed two-hop knowledge graph reasoning.
- Evidence validation and clause-level semantic validation.
- Alternative evidence-path recovery.
- Answer generation with source citations.
- Visualization of predicted graph relationships.
- Supporting evidence passages for each graph hop.
- Inspection of structured JSON input and inference output.
- Mission dataset overview and dataset split visualization.
- Insufficient-evidence handling and unsupported-question validation.

#### System Workflow

Natural Language Question → Query Validation → Structured Input → Final Inference Pipeline → Typed Graph Reasoning → Evidence-backed Answer → Interactive Visualization

The application loads the final candidate using `initialize_final_pipeline()` and executes structured queries using `run_final_inference()`.

The previously identified P104 semantic error is rejected by the final pipeline before graph reasoning.

#### Implementation Files

| File | Description |
|---|---|
| `app.py` | Streamlit application and final inference integration |
| `src/question_parser.py` | Natural language question processing |
| `src/ui_query.py` | Query validation and UI adapter |
| `src/final_pipeline.py` | Frozen final inference pipeline |
| `src/semantic_guard.py` | Clause-level semantic validation |
| `ui/index.html` | Frontend layout |
| `ui/style.css` | Interface styling |
| `ui/app.js` | Frontend interactions and result visualization |
| `ui/hero.png` | Hero illustration |
| `ui/missions/` | Five illustrative mission images |
| `requirements-ui.txt` | Streamlit dependency |
| `ui_smoke_test.py` | Automated UI backend validation |

#### Running the Application

Activate the Python virtual environment and install the required dependencies:

```bash
python -m pip install -r requirements.txt
python -m pip install -r requirements-ui.txt
```

Launch the application:

```bash
python -m streamlit run app.py
```

Open http://localhost:8501 in a browser.

#### Example Queries

| Question | Expected Answer or Decision |
|---|---|
| What does APXS carried by Pragyan measure? | Elemental composition |
| What does ILSA carried by Vikram measure? | Seismicity |
| What does LIBS carried by Pragyan measure? | Elemental composition |
| Which instrument on Vikram measures lunar temperature? | ChaSTE |
| What does ChaSTE carried by Vikram measure? | Temperature, Thermal conductivity |
| Which instrument on Vikram measures seismicity? | ILSA |
| What does APXS carried by Vikram measure? | Insufficient evidence |
| What is the population of Mars? | Unsupported question |

#### Automated Validation Results

The UI backend was tested against the frozen final inference candidate using:

```bash
python ui_smoke_test.py
```

| Validation Category | Passed | Failed |
|---|---:|---:|
| Supported questions | 4 | 0 |
| Insufficient-evidence handling | 1 | 0 |
| Unsupported-question rejection | 3 | 0 |
| P104 semantic error correction | 1 | 0 |
| Reverse seismicity reasoning | 1 | 0 |
| Final candidate configuration | 1 | 0 |
| Final graph validation | 1 | 0 |
| **Total** | **12** | **0** |

All 12 automated UI backend smoke tests passed.
The UI backend smoke tests were executed again on 18 December 2026 after final release preparation.

All 12 tests passed successfully, confirming that the application continues to use the frozen final candidate P03_D18_final_v1 with semantic validation enabled and 15 accepted graph edges.

No additional UI implementation changes were required.

#### Final Graph Configuration

| Parameter | Value |
|---|---|
| Candidate ID | P03_D18_final_v1 |
| Selected setting | B - Improved |
| Selected model | Linear baseline |
| Semantic validation | Enabled |
| Predicted edge records | 18 |
| Accepted edge records | 15 |
| Rejected edge records | 3 |
| P104 unsupported relationship | Rejected |

The final graph excludes the incorrect ChaSTE-to-seismicity relationship.

ChaSTE correctly returns temperature and thermal conductivity, while ILSA is returned for seismicity.

#### Manual UI Verification

| Validation | Result |
|---|---|
| Application loading | PASS |
| Example question responses | PASS |
| Both source passages displayed | PASS |
| Graph visualization | PASS |
| Absence of incorrect P104 review warnings | PASS |
| Final graph edge counts | PASS |
| **Total** | **6/6 PASS** |

#### Post-Integration Reproducibility

| Validation | Result |
|---|---|
| Automated UI backend smoke tests | 12/12 PASS |
| Manual UI verification | 6/6 PASS |
| Standalone release replay | 2/2 PASS |
| Expected and observed release outputs | Exact match |
| Frozen candidate asset integrity | 24/24 PASS |
| Frozen asset modifications | None |
| Model retraining | Not performed |
| Sealed test reevaluation | Not performed |
| Existing UI design | Preserved |

All 24 registered frozen candidate assets matched their original SHA-256 fingerprints exactly after UI integration.

The standalone supported two-hop and missing-second-edge demonstration outputs remained identical to the saved expected outputs.

#### Fresh-Clone and Clean-Environment Verification

The complete packaged inference pipeline and interactive
ASTRA-KG application were independently rehearsed using
a fresh GitHub clone and an isolated Python environment
on 17 December 2026.

Verified branch: `project-implementation`

Verified Git revision: `7b5077f`

| Validation | Result |
|---|---|
| Fresh GitHub repository clone | PASS |
| Branch and revision verification | PASS |
| Fresh Python 3.11.9 environment | PASS |
| System site packages | Disabled |
| Core dependency installation | PASS |
| UI dependency installation | PASS |
| Dependency compatibility | PASS |
| Standalone inference replay | 2/2 PASS |
| Expected output agreement | Exact match |
| Automated UI backend tests | 12/12 PASS |
| Manual browser verification | 6/6 PASS |
| Frozen candidate asset integrity | 24/24 PASS |
| Final repository working tree | Clean |
| Model retraining | Not performed |
| Sealed test reevaluation | Not performed |

The packaged inference pipeline and interactive UI
successfully executed using only the freshly cloned
repository and newly installed dependencies.

All 24 frozen candidate assets matched their original
SHA-256 fingerprints exactly.

No original repository files or frozen candidate assets
were modified during verification.

Retrieval-index rebuilding and sealed reevaluation
were outside the scope of this rehearsal.

#### Scope and Limitations

- Live inference is restricted to the Chandrayaan-3 development graph.
- Natural language processing supports defined question patterns rather than unrestricted conversational queries.
- Answers use locally prepared evidence, not live web searches.
- Clause-level semantic validation is a heuristic and does not guarantee correctness for arbitrary unseen relationships.
- Defensive manual-review safeguards remain available for unexpected recurrence of the previously identified P104 error.
- Mission images are AI-generated illustrations for visual presentation.
- UI validation was performed using the existing Python environment.
- Fresh-clone execution and clean-environment UI verification have been completed successfully.
- Retrieval-index rebuilding was not included in the fresh-clone rehearsal.
- The trained model, frozen candidate assets and sealed evaluation dataset remain unchanged.

The user interface serves as a presentation and interaction layer over the frozen final inference pipeline without modifying the underlying model or reasoning logic.

## Project Structure

- src/ - Reusable implementation code
- tests/ - Automated tests
- Data/ - Input datasets
- Output/ - Project artifacts and results
- Output/indexes/ - Lexical and dense search indexes
- Output/model/ - Saved linear baseline model and preprocessing
- Output/neural_model/ - Saved neural weights and reusable loader
- Practice/ - Daily practice notebooks
- Sealed/ - Private evaluation files, maintained locally

## Setup

Python 3.11

Install the project dependencies:

    pip install -r requirements.txt

Additional retrieval dependencies, if not already installed:

    pip install sentence-transformers scikit-learn scipy joblib

The search indexes were built using CPU-based inference.
Exact environment versions are recorded in
Output/indexes/index_metadata.json.

## Run the Parser

    python src/parse_cards.py --input Data/raw_annotations.jsonl --output Output

## Rebuild Search Indexes

    python src/build_search_indexes.py --cards Output/cards.jsonl --output Verification/rebuilt_indexes

The lexical vocabulary is fitted using training sentences only.
Both indexes contain the same 40 eligible source sentences.

Gold relation labels and sealed evaluation questions are
excluded from indexed text.

## Reload Saved Relation Models

The linear baseline and neural model use the same
training-fitted preprocessing and frozen feature order.

### Linear Baseline

- Model directory: Output/model/
- Loader: Output/model/load_baseline.py
- Weights: Output/model/baseline_weights.npz

### Neural Model

- Model directory: Output/neural_model/
- Loader: Output/neural_model/load_neural.py
- Weights: Output/neural_model/neural_weights.npz

Both loaders reproduce relation predictions from saved
model artifacts without retraining.

The neural loader reuses the baseline feature transformation
and implements ReLU and softmax inference using NumPy.

## Rebuild Graph Reasoning Component

    python src/run_graph_reasoning.py

The standalone script verifies input fingerprints,
validates source records, builds typed adjacency lists,
and reproduces the two-hop graph paths.

The rebuilt component output matches the original
output byte for byte.

## Run the Integrated Inference Pipeline

```bash
python src/run_inference.py --input Output/day13_demo_input.json --output Output/day13_demo_output.json
```

The integrated pipeline loads the saved linear model, prepares features, predicts relationships, validates graph edges and performs evidence-backed two-hop reasoning.

The pipeline returns structured answers with graph paths, evidence IDs and source passages.

Missing required fields return invalid_input, while missing required graph relationships return insufficient_evidence.

## Replay Saved Inference Examples

```bash
python Output/run_day13_pipeline.py --examples Output/examples.jsonl --output Output/day13_replay_results.jsonl
```

The standalone replay script reproduces valid-input, missing-field and missing-edge scenarios using saved expected outputs.

Controlled edge removal is performed only on a temporary graph copy for validation.

All three example responses were reproduced exactly without retraining the model or modifying the original graph.

## Run the Day 16 Benchmark

Execute the complete benchmark notebook from the project root using PowerShell:

    python -m jupyter nbconvert --to notebook --execute Practice/day16_workbook.ipynb --output day16_replay.ipynb --output-dir "$env:TEMP" --ExecutePreprocessor.timeout=600

The notebook verifies the frozen evaluation cohort, reproduces the baseline metrics, evaluates the frozen candidate and generates the benchmark and failure analysis artifacts.

## Replay the Frozen Candidate Demonstration

    python Output/run_day15_replay.py --inputs Output/day15_replay_inputs.jsonl --output Output/day16_demo_outputs.jsonl

The demonstration covers normal two-hop reasoning, alternative valid path recovery and missing-second-edge handling.

All three responses match the frozen Day 15 outputs without modifying the original graph.

## Run the Day 17 Stress Tests

Execute the complete stress-test notebook from the project root using PowerShell:

```powershell
python -m jupyter nbconvert --to notebook --execute Practice/day17_workbook.ipynb --output day17_replay.ipynb --output-dir "$env:TEMP" --ExecutePreprocessor.timeout=600
```

The notebook loads the frozen candidate, executes original and disturbed graph inputs, calculates stress-test metrics and generates the correction proposal.

The reusable transformation is available in `src/stress_transform.py`.

The transformation removes selected second-hop relationships from temporary graph copies without modifying the original graph.

The original Day 9 sealed query file must be available in the external Week 2 materials directory for checksum verification.

### Day 18 Final Candidate and Evaluation

The Day 18 implementation is available in `Practice/day18_workbook.ipynb`.

The final candidate reuses the saved linear baseline model and training-fitted preprocessing with additional clause-level semantic validation.

Reusable implementation modules:

| File | Purpose |
|---|---|
| `src/semantic_guard.py` | Relation-aware clause-level semantic validation |
| `src/final_pipeline.py` | Improved inference pipeline |
| `src/final_evaluation.py` | Partition-level relation evaluation |

The frozen candidate configuration is available in `Output/day18_final_candidate.json`.

The consolidated evaluation results are available in `Output/day18_final_summary.json`.

The original sealed model partition and query files are maintained outside the working repository.

Sealed relation and retrieval evaluations have already been completed. Execution markers prevent accidental repeated sealed evaluation.

The complete Day 18 notebook should not be executed again without an explicitly authorized evaluation protocol.

Individual sealed predictions and ground-truth labels are retained locally and excluded from Git tracking.

## Day 19 Release Candidate and Clean Environment Execution

The final standalone release candidate is documented in `Output/release_candidate.md`.

### Create a Fresh Python Environment

Python version: 3.11.9

From the repository root using PowerShell:

```powershell
python -m venv .venv-release
.\.venv-release\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pip check
```

### Run the Final Release Candidate

```bash
python Output/run_day19_release.py --input Output/day19_sample_input.json --output Output/day19_observed_output.json
```

The standalone release script executes two demonstration scenarios:

- Supported two-hop reasoning with both source passages.
- Missing second-edge handling with insufficient-evidence rejection.

The observed output can be compared with `Output/day19_expected_output.json`.

Both demonstration scenarios reproduced their saved expected outputs exactly during the clean-environment rehearsal.

### Release Documentation

| File | Purpose |
| --- | --- |
| `Output/day19_release_README.md` | Release setup and execution instructions |
| `Output/model_card.md` | Model documentation and evaluation results |
| `Output/day19_clean_requirements.txt` | Exact installed dependency versions |
| `Output/day19_clean_run_log.md` | Clean-environment rehearsal evidence |
| `Output/release_candidate.md` | Final release candidate documentation |
| `Output/day20_demo_script.md` | Final demonstration instructions |
| `Output/day19_known_limitations.md` | Documented limitations |

The clean-environment rehearsal used the existing repository and saved candidate assets. The optional Streamlit UI and retrieval-index rebuilding were outside the rehearsal scope.

No model retraining or sealed test reevaluation is required to execute the packaged demonstration.

## Day 20 Final Project Release

The final Space Mission Knowledge Graph release was prepared and verified on 18 December 2026.

### Release Information

| Parameter | Value |
| --- | --- |
| Project ID | P03 |
| Candidate ID | P03_D18_final_v1 |
| Selected setting | B - Improved |
| Selected model | Linear baseline |
| Release tag | P03-v1.0.0 |
| Release revision | 11f0de398c9164e569c18f999a8a54020c87246d |
| Final release evidence commit | ceabe7f |
| Python version | 3.11.9 |
| Release verification | PASS |
| Submission status | Ready for submission |

### Final Project Archive

The verified release archive is available at:

`Output/P03_Space_Mission_Knowledge_Graph_Final_Release.zip`

The archive contains the committed project source, saved model assets, preprocessing configuration, documentation, evaluation results and demonstration evidence.

### Run the Packaged Project

Extract the final ZIP archive and open the extracted project root.

Create and activate a Python virtual environment using PowerShell:

```powershell
python -m venv .venv-release
.\.venv-release\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pip check
```

Execute the standalone demonstration:

```bash
python Output/run_day19_release.py --input Output/day19_sample_input.json --output Output/day19_observed_output.json
```

The observed outputs can be compared with:

`Output/day19_expected_output.json`

### Expected Demonstration Results

| Record ID | Expected Answer | Expected Status |
| --- | --- | --- |
| D19_DEMO001 | ChaSTE | supported_candidate |
| D19_DEMO002 | Insufficient evidence | insufficient_evidence |

Both demonstration scenarios reproduced their expected outputs exactly during final archive verification.

### Launch the Interactive UI

Install the additional UI dependencies:

```bash
python -m pip install -r requirements-ui.txt
```

Launch the application:

```bash
python -m streamlit run app.py
```

Open http://localhost:8501 in a browser.

### Verify the UI Backend

```bash
python ui_smoke_test.py
```

Expected result:

```text
UI backend smoke tests: 12/12 PASS
```

No model retraining or sealed test reevaluation is required to execute the final packaged project.

### Release References

- [Frozen Release P03-v1.0.0](https://github.com/MIIH2027/zeai-mih2026-arunadevi/tree/P03-v1.0.0)
- [Final Project Archive](Output/P03_Space_Mission_Knowledge_Graph_Final_Release.zip)
- [Final Submission Record](Output/day20_submission_record.md)
- [Final Release Notes](Output/day20_final_release_notes.md)
- [Model Card](Output/model_card.md)

## Current Results

### Dataset Validation

| Metric | Count |
| --- | ---: |
| Raw records | 41 |
| Accepted cards | 40 |
| Rejected records | 1 |
| Duplicate records | 0 |
| Candidate relation pairs | 120 |
| Mission families | 5 |
| Source records | 13 |
| Feature records | 120 |
| Evidence map records | 120 |

All four parser output checksums matched after restructuring.

### Mission-Family Partitions

| Partition | Mission Families | Cards | Pairs |
| --- | --- | ---: | ---: |
| Training | JWST, Hubble, Perseverance | 24 | 73 |
| Development | Chandrayaan-3 | 8 | 26 |
| Sealed Test | Aditya-L1 | 8 | 21 |
| Total | 5 families | 40 | 120 |

Mission families are assigned to separate partitions to
reduce leakage between training and evaluation.

### Relation Distribution

| Partition | Carries | Measures | Unrelated |
| --- | ---: | ---: | ---: |
| Training | 15 | 28 | 30 |
| Development | 6 | 9 | 11 |
| Sealed Test | 0 | 12 | 9 |
| Total | 21 | 49 | 50 |

### Search Indexes

| Index | Method | Matrix Shape |
| --- | --- | --- |
| Lexical | TF-IDF | 40 x 513 |
| Dense | all-MiniLM-L6-v2 | 40 x 384 |

### Development Retrieval Performance

Evaluation was conducted using eight answerable development
queries. Two-hop coverage was reviewed separately using four
two-hop queries.

| Metric | Lexical | Dense |
| --- | ---: | ---: |
| Hit@1 | 37.5% | 75.0% |
| Hit@3 | 62.5% | 100.0% |
| MRR@3 | 0.5000 | 0.8333 |
| Conditional two-hop coverage | 25.0% | 75.0% |

Dense retrieval performed better on the current development
queries. However, retrieval hits alone do not establish
complete answer correctness.

### Reproducibility and Integrity

| Validation | Result |
| --- | --- |
| Mission-family isolation | PASS |
| Model partition isolation | PASS |
| Model input leakage checks | 10/10 PASS |
| Index isolation checks | 6/6 PASS |
| Ranking validation | 7/7 PASS |
| Gold-label removal experiment | 120/120 identical |
| Index file integrity | 7/7 PASS |
| Sealed structural validation | 9/9 PASS |
| Final manifest validation | 11/11 PASS |
| Frozen artifact verification | 13/13 PASS |
| Rebuilt partition assignments | 120/120 identical |
| Final index reproducibility | 7/7 PASS |
| Maximum dense embedding difference | 0.0 |

### Relation Extraction Performance

All models were evaluated using the same 26 frozen
development candidate pairs from Chandrayaan-3.

| Model | Accuracy | Macro F1 |
| --- | ---: | ---: |
| Majority-class reference | 42.31% | 19.82% |
| NumPy linear baseline | 88.46% | 89.97% |
| Neural MLP | 84.62% | 84.44% |

### Relation-wise F1 Comparison

| Relation | Linear Baseline | Neural MLP |
| --- | ---: | ---: |
| Carries | 100.00% | 83.33% |
| Measures | 85.71% | 90.00% |
| Unrelated | 84.21% | 80.00% |

The linear baseline performs better overall on the current
development split. The neural model improves measures-class
F1 but introduces a regression in carries classification.

### Neural Model Configuration

| Parameter | Value |
| --- | --- |
| Input features | 61 |
| Hidden units | 16 |
| Output classes | 3 |
| Activation | ReLU |
| Optimizer | Adam |
| Random seed | 7 |
| Training examples | 73 |
| Development examples | 26 |
| Training iterations | 288 |
| Training accuracy | 100% |
| Development accuracy | 84.62% |

### Paired Prediction Outcomes

| Outcome | Count |
| --- | ---: |
| Both models correct | 22 |
| Neural model only correct | 0 |
| Linear baseline only correct | 1 |
| Both models incorrect | 3 |
| Models agree | 24 |
| Models disagree | 2 |

### Directed Graph Evaluation

| Metric | Linear Baseline | Neural MLP |
| --- | ---: | ---: |
| Edge records | 18 | 17 |
| Unique predicted triples | 14 | 13 |
| Unique gold triples | 11 | 11 |
| True positives | 11 | 10 |
| False positives | 3 | 3 |
| False negatives | 0 | 1 |
| Precision | 78.57% | 76.92% |
| Recall | 100.00% | 90.91% |
| F1 | 88.00% | 83.33% |

Edge records retain individual evidence references.
Exact triple evaluation removes duplicate directed triples
before calculating graph precision, recall and F1.

Predicted edges are experimental model outputs and must not
be treated as independently verified facts.

### Model Reproducibility

| Validation | Result |
| --- | --- |
| Baseline three-ID replay | 3/3 PASS |
| Baseline development reload | 26/26 PASS |
| Neural three-ID replay | 3/3 PASS |
| Neural development reload | 26/26 PASS |
| Neural maximum probability difference | 0.0 |
| Neural endpoint evidence checks | 34/34 PASS |
| Neural graph validation | 19/19 PASS |
| Frozen artifact preservation | 13/13 PASS |
| Sealed test model evaluation | Not performed |

### Day 12 - Component Performance

| Metric | Linear OFF | Linear ON | Neural OFF | Neural ON |
| --- | ---: | ---: | ---: | ---: |
| Correct predictions | 23/26 | 25/26 | 22/26 | 24/26 |
| Relation accuracy | 88.46% | 96.15% | 84.62% | 92.31% |
| False-positive edges | 3 | 1 | 3 | 1 |
| Missing edges | 0 | 0 | 1 | 1 |
| Complete two-hop answers | 0/4 | 4/4 | 0/4 | 3/4 |

Both models improved by 7.69 percentage points after
enabling the second component.

### Two-Hop Graph Evaluation

| Metric | Linear | Neural |
| --- | ---: | ---: |
| Accepted edge records | 16 | 15 |
| Rejected edge records | 2 | 2 |
| Total evidence path records | 11 | 9 |
| Semantically supported paths | 10 | 8 |
| Unsupported paths | 1 | 1 |
| Supported path fraction | 90.91% | 88.89% |
| Complete answer coverage | 100% | 75% |

The selected configuration is the linear baseline with
typed graph reasoning.

The selected model achieved a macro F1 of 96.66%.

Question coverage uses all four structured development
questions as its denominator. Path support uses all
returned evidence path records as its denominator.

The disabled configuration does not perform graph joins.

### Day 12 Reproducibility

| Validation | Result |
| --- | --- |
| Input fingerprint verification | PASS |
| Component fingerprint verification | PASS |
| Independent execution | PASS |
| Rebuilt path records | 20/20 |
| Selected linear path records | 11/11 |
| Original and rebuilt output comparison | Identical |
| SHA-256 fingerprint comparison | Identical |
| Complete two-hop demonstration | PASS |
| Missing second-edge demonstration | PASS |
| Sealed test evaluation | Not performed |

### Day 13 - Integrated Inference Performance

| **Metric** | **Result** |
| --- | --- |
| Development candidate pairs | 26 |
| Encoded model features | 61 |
| Predicted edge records | 18 |
| Accepted edge records | 16 |
| Rejected edge records | 2 |
| Structured development questions | 4 |
| Complete two-hop answers | 4/4 |
| Returned evidence paths | 10 |
| Two-hop evidence coverage | 100% |
| Execution trace records | 21 |
| Execution stages per input | 7 |

The integrated inference pipeline uses the selected linear baseline with typed graph reasoning.

Two-hop evidence coverage uses all four structured development questions as its denominator, including unanswered questions.

Complete evidence-path coverage does not establish semantic answer correctness.

### Inference Scenario Validation

| **Record ID** | **Scenario** | **Output Status** | **Result** |
| --- | --- | --- | --- |
| TRACE001 | Valid input | supported_candidate | PASS |
| TRACE002 | Missing required field | invalid_input | PASS |
| TRACE003 | Missing second graph edge | insufficient_evidence | PASS |

The valid-input scenario returned ChaSTE with both supporting source passages.

The missing-field scenario was rejected before model inference.

The missing-edge scenario returned insufficient evidence without modifying the original graph.

### Day 13 Reproducibility

| **Validation** | **Result** |
| --- | --- |
| Saved model prediction replay | 26/26 PASS |
| Saved edge reproduction | 18/18 PASS |
| Execution trace completeness | 21/21 PASS |
| Stable record ID validation | PASS |
| Output contract validation | PASS |
| Original graph preservation | PASS |
| Missing-field CLI validation | PASS |
| Notebook example replay | 3/3 PASS |
| Standalone example replay | 3/3 PASS |
| Exact output reproduction | 3/3 PASS |
| Implementation fingerprints recorded | 6 |
| Previous artifact integrity | 4/4 PASS |
| Sealed query fingerprint | PASS |
| Sealed model partition fingerprint | PASS |
| External sealed data isolation | PASS |
| Sealed test evaluation | Not performed |

## Day 14 - Failure Handling Regression

Run the regression replay:

    python Output/run_day14_regression.py

### Validation Results

| Metric | Result |
|---|---|
| Controlled evaluation | 9/9 PASS |
| Regression replay | 9/9 PASS |
| Structured development evidence coverage | 4/4 (100%) |
| Unnecessary development deferrals | 0/4 |
| Unsafe acceptances in controlled cases | 0 |
| Deterministic replay | PASS |
| Sealed query integrity | PASS |
| Sealed model partition integrity | PASS |
| Sealed test evaluation | Not performed |

### Known Limitations

- The known P104 semantic false positive remains unresolved.
- Evidence validation confirms evidence availability and completeness,
  but does not guarantee semantic correctness.
- Sealed test semantic review remains pending.

## Day 16 - Benchmark and Diagnose

### Evaluation Cohort

| Parameter | Value |
| --- | --- |
| Evaluation split | Development |
| Mission family | Chandrayaan-3 (F01) |
| Relation records | 26 |
| Unique gold triples | 11 |
| Structured two-hop questions | 4 |
| Training overlap | 0 |
| Sealed overlap | 0 |
| Selected model | Linear baseline with typed graph reasoning and evidence guard |

### Benchmark Results

| Metric | Day 10 Linear | Day 11 Neural | Frozen Day 15 Candidate |
| --- | ---: | ---: | ---: |
| Correct predictions | 23/26 | 22/26 | 25/26 |
| Relation accuracy | 88.46% | 84.62% | 96.15% |
| Macro F1 | 89.97% | 84.44% | 96.66% |
| Unique predicted triples | 14 | 13 | 12 |
| Complete triple matches | 11/11 | 10/11 | 11/11 |
| False-positive triples | 3 | 3 | 1 |
| Missing triples | 0 | 1 | 0 |
| Triple precision | 78.57% | 76.92% | 91.67% |
| Triple recall | 100% | 90.91% | 100% |
| Triple F1 | 88.00% | 83.33% | 95.65% |
| Complete two-hop answers | 0/4 | 0/4 | 4/4 |

The frozen candidate achieved an accuracy improvement of 7.69 percentage points compared with the original linear baseline.

The baseline and neural two-hop results represent the component-off configuration, where graph joining was not enabled.

The linear baseline predictions were freshly reproduced, while the neural metrics were recomputed from saved predictions.

### Group-wise Evaluation

| Relation | Records | Linear Correct | Neural Correct | Candidate Correct |
| --- | ---: | ---: | ---: | ---: |
| carries | 6 | 6 | 5 | 6 |
| measures | 9 | 9 | 9 | 9 |
| unrelated | 11 | 8 | 8 | 10 |
| Total | 26 | 23 | 22 | 25 |

The candidate correctly classified all carries and measures records.

The unrelated class accuracy improved from 72.73% to 90.91%.

The pooled group accuracy matched the overall benchmark accuracy of 25/26 (96.15%).

### Paired Prediction Outcomes

| Outcome | Count |
| --- | ---: |
| Both baseline and candidate correct | 23 |
| Candidate improved | 2 |
| Candidate regressed | 0 |
| Both baseline and candidate incorrect | 1 |

The improved records were P015 and P108.

P104 remains the highest-priority semantic relation failure.

### Highest-Priority Failure Diagnosis

| Parameter | Observation |
| --- | --- |
| Pair ID | P104 |
| Edge ID | BE014 |
| Sentence ID | SENT036 |
| Expected relation | unrelated |
| Predicted relation | measures |
| Linear confidence | 90.67% |
| Neural confidence | 99.37% |
| Failure category | Cross-clause semantic relation error |
| Priority | High |

Both models incorrectly associated ChaSTE with seismicity.

The source passage describes ChaSTE as measuring thermal conductivity and temperature, while ILSA measures seismicity.

The incorrect relationship passed entity type and source-record validation but lacked semantic support.

The primary failure was identified as semantic relation classification, with a contributing limitation in graph decision logic.

Individual feature contributions were not experimentally isolated.

P101 is a valid carries relationship that crosses a semicolon. Therefore, rejecting all cross-clause relationships would introduce unnecessary errors.

### Supported Two-Hop Answer Evaluation

| Metric | Result |
| --- | --- |
| Structured development questions | 4 |
| Complete supported answers | 4 |
| Supported answer fraction | 100% |
| Evaluation IDs | DEV005, DEV006, DEV007, DEV008 |

The numerator includes questions with complete answers for all expected observables, supported by both required graph relationships and their source evidence.

The denominator includes all four locked structured development questions, including incomplete or unanswered cases.

The demonstration cases and sealed queries are excluded from this denominator.

This result does not establish end-to-end natural language question-answering accuracy.

### Historical Retrieval Reference

| Metric | Lexical | Dense |
| --- | ---: | ---: |
| Answerable development queries | 8 | 8 |
| Hit@3 successful queries | 5 | 8 |
| Hit@3 | 62.50% | 100% |

The retrieval metrics were recomputed from previously saved evaluation results. Fresh retrieval execution was not performed.

### Demonstration Verification

| Record ID | Scenario | Observed Status | Validation |
| --- | --- | --- | --- |
| TRACE001 | Normal two-hop reasoning | supported_candidate | PASS |
| D14_T007 | Alternative valid path | supported_candidate | PASS |
| D14_T002 | Missing second edge | insufficient_evidence | PASS |

The normal demonstration returned ChaSTE as the instrument on Vikram that measures lunar temperature, supported by SENT005 and SENT001.

When the required second edge was removed, the pipeline returned insufficient evidence.

All three fresh demonstration responses matched the frozen Day 15 outputs.

### Day 16 Reproducibility and Integrity

| Validation | Result |
| --- | --- |
| Locked development cohort | 26/26 PASS |
| Baseline prediction reproduction | 26/26 PASS |
| Frozen input fingerprints | 11/11 PASS |
| Frozen checkpoint verification | 57/57 validated |
| Fresh demonstration execution | 3/3 PASS |
| Frozen response comparison | 3/3 PASS |
| Original graph preservation | PASS |
| Sealed query checksum | PASS |
| Sealed model partition checksum | PASS |
| Development and sealed overlap | 0 |
| Fresh notebook execution | PASS |
| Model retraining | Not performed |
| Decision logic modification | Not performed |
| Sealed test evaluation | Not performed |

The checkpoint verification included 56 exact artifact matches and one verified documentation-only update.

### Day 16 Validation Summary

| Task | Checks Passed | Status |
| --- | ---: | --- |
| Task 1 - Lock evaluation cohort | 13/13 | PASS |
| Task 2 - Paired benchmark evaluation | 11/11 | PASS |
| Task 3 - Group-wise failure diagnosis | 12/12 | PASS |
| Task 4 - Final benchmark and handoff | 17/17 | PASS |
| Total | 53/53 | PASS |

All four assigned tasks were completed successfully.

The complete notebook was executed again using a fresh Jupyter kernel, and all 53 validation checks passed.

The Day 17 handoff is ready.

## Day 17 - Stress-test One Weakness

### Stress-test Configuration

| Parameter | Value |
| --- | --- |
| Selected model | Linear baseline with typed graph reasoning and evidence guard |
| Evaluation split | Development |
| Mission family | Chandrayaan-3 (F01) |
| Development relation records | 26 |
| Structured development questions | 4 |
| Accepted graph edges | 16 |
| Stress condition | Missing second edge |
| Paired stress cases | 6 |
| Model retraining | Not performed |
| Decision logic modification | Not performed |

The experiment removes selected measures relationships from temporary copies of the accepted graph.

The underlying factual relationships remain unchanged, while query answerability depends on the availability of complete supporting evidence.

### Paired Stress-test Results

| Stress ID | Query ID | Removed Edges | Original Paths | Modified Paths | Modified Decision | Result |
| --- | --- | --- | ---: | ---: | --- | --- |
| D17_S001 | DEV005 | BE002 | 2 | 0 | insufficient_evidence | PASS |
| D17_S002 | DEV006 | BE003 | 2 | 1 | supported_candidate | PASS |
| D17_S003 | DEV006 | BE003, BE013 | 2 | 0 | insufficient_evidence | PASS |
| D17_S004 | DEV007 | BE017 | 4 | 2 | supported_candidate | PASS |
| D17_S005 | DEV007 | BE006, BE017 | 4 | 0 | insufficient_evidence | PASS |
| D17_S006 | DEV008 | BE007 | 2 | 0 | insufficient_evidence | PASS |

All six original stress inputs produced supported answers.

Four modified inputs correctly returned insufficient evidence because the required second-hop relationships were unavailable.

Two modified inputs preserved their original answers because alternative valid evidence paths remained available.

### Stress-test Evaluation Metrics

| Metric | Result |
| --- | --- |
| Total stress cases | 6 |
| Passed cases | 6/6 |
| Failed cases | 0 |
| Decision flips | 4 |
| Decision flip rate | 66.67% (4/6) |
| Necessary review rate | 100% (4/4) |
| Unnecessary review rate | 0% (0/2) |
| Missed reviews | 0 |
| Supported answer preservation | 100% (2/2) |
| Stress-test success rate | 100% (6/6) |

The decision flip rate measures changes between original and disturbed decisions. It does not represent an error rate.

All four observed decision changes were expected and necessary.

The six stress cases form a separate robustness evaluation cohort and do not replace the original four-question two-hop evaluation denominator.

### Missing Second-edge Demonstration

| Parameter | Observation |
| --- | --- |
| Stress ID | D17_S001 |
| Query ID | DEV005 |
| Spacecraft | Vikram |
| Instrument | ChaSTE |
| Original answer | Thermal conductivity, Temperature |
| First-hop edge | BE008 |
| Second-hop edges | BE001, BE002 |
| Removed edge | BE002 |
| Original status | supported_candidate |
| Modified status | insufficient_evidence |
| Failure reason | Required graph edge is unavailable: OBS_LUNAR_TEMP |
| Validation | PASS |

The original response contained complete supporting evidence for both requested observables.

Removing BE002 prevented the pipeline from supporting the temperature relationship.

The pipeline correctly returned insufficient evidence instead of providing an incomplete answer.

### Alternative Evidence Recovery

For D17_S002, removing BE003 preserved the alternative second-hop relationship BE013.

The pipeline retained the original seismicity answer.

For D17_S004, removing BE017 preserved alternative evidence through BE006.

The pipeline retained the original elemental composition answer.

These results demonstrate that removing one relationship does not necessarily make a query unanswerable when another valid evidence path remains available.

### Reusable Stress Transformation

The reusable transformation is implemented in `src/stress_transform.py`.

The `remove_second_edges()` function:

- Creates a deep copy of the accepted graph edges.
- Validates the selected edge identifiers.
- Ensures that only measures relationships are removed.
- Removes the specified second-hop relationships.
- Preserves the original graph.

Reusable transformation replay: 6/6 PASS.

### Correction Proposal

No incorrect missing-edge handling behaviour was observed in the six controlled stress cases.

The proposed action is to preserve the existing evidence guard and alternative-path lookup mechanism and include the six stress cases in future regression testing.

The remaining P104 semantic relation error requires a separate improvement.

The proposed correction is relation-aware clause-level semantic validation to determine whether an instrument and observable are associated within the relevant source clause.

| Proposed Success Condition | Target |
| --- | --- |
| P104 relation correction | unrelated |
| Newly introduced development errors | 0 |
| Development relation accuracy | 26/26 (100%) |
| Complete supported two-hop answers | 4/4 |
| Missing-edge regression cases | 6/6 PASS |
| Necessary review rate | 100% |
| Unnecessary review rate | 0% |
| Supported answer preservation | 100% |

These are proposed success conditions, not achieved evaluation results.

The semantic correction has not been implemented or evaluated.

### Day 17 Reproducibility and Integrity

| Validation | Result |
| --- | --- |
| Original candidate response replay | 4/4 PASS |
| Paired stress-test validation | 6/6 PASS |
| Reusable transformation replay | 6/6 PASS |
| Original graph preservation | PASS |
| Day 16 artifact integrity | PASS |
| Sealed query checksum | PASS |
| Required artifact validation | 10/10 PASS |
| Fresh notebook execution | PASS |
| Model retraining | Not performed |
| Decision logic modification | Not performed |
| Sealed test evaluation | Not performed |

All four assigned tasks were completed successfully.

The complete Day 17 notebook was executed in a fresh Jupyter kernel using the existing Python environment.

The results demonstrate correct missing-second-edge handling across the six controlled development cases.

### Day 18 - Final Model Selection and Evaluation

#### Final Candidate Configuration

| Parameter | Value |
|---|---|
| Selected setting | B - Improved |
| Selected model | Linear baseline |
| Second component | Typed graph reasoning |
| Evidence validation | Enabled |
| Semantic validation | Enabled |
| Prediction strategy | Argmax |
| Development family | Chandrayaan-3 (F01) |
| Sealed family | Aditya-L1 (F05) |
| Frozen asset fingerprints | 24 |
| Model retraining | Not performed |
| Post-evaluation tuning | Not performed |

**Frozen Git revision:** `aa04d6d90c7aae1795033df83edb7d09dd714b3f`

#### Development Performance Comparison

| Metric | Original Candidate | Improved Candidate |
|---|---:|---:|
| Evaluated relation pairs | 26 | 26 |
| Correct predictions | 25 | 26 |
| Relation accuracy | 96.15% | 100% |
| Macro F1 | 0.966583 | 1.000000 |
| Accepted edge records | 16 | 15 |
| Rejected edge records | 2 | 3 |
| Complete supported two-hop answers | 4/4 | 4/4 |

The improved candidate corrected P104 by rejecting the semantically unsupported ChaSTE-to-seismicity relationship.

The additional validation applies to `measures` relationships and checks whether explicitly identified entities occur within the same relevant clause.

Valid `carries` relationships are preserved.

No new development relation errors were introduced.

#### Stress Regression Validation

| Metric | Result |
|---|---:|
| Total stress cases | 6 |
| Passed cases | 6/6 |
| Failed cases | 0 |
| Necessary reviews | 4/4 |
| Unnecessary reviews | 0/2 |
| Supported answer preservation | 2/2 |
| Stress regression success rate | 100% |

The semantic improvement preserved the existing missing-edge handling and alternative evidence recovery capabilities.

#### Sealed Relation Evaluation

The final candidate was frozen before evaluating the original sealed relation partition.

| Metric | Result |
|---|---:|
| Sealed relation pairs | 21 |
| Correct predictions | 21 |
| Incorrect predictions | 0 |
| Relation accuracy | 100% |
| Macro F1 | 0.666667 |
| Weighted F1 | 1.000000 |
| Accepted edge records | 12 |
| Rejected edge records | 0 |
| Sealed-training pair-ID overlap | 0 |
| Sealed-development pair-ID overlap | 0 |

#### Sealed Class-wise Evaluation

| Relation | Support | Correct Predictions |
|---|---:|---:|
| carries | 0 | 0 |
| measures | 12 | 12 |
| unrelated | 9 | 9 |
| Total | 21 | 21 |

The fixed three-class macro F1 calculation assigns zero F1 to the absent `carries` class.

Therefore, the sealed macro F1 is 0.666667 despite all available relation predictions being correct.

#### Sealed Confusion Matrix

| Actual / Predicted | carries | measures | unrelated |
|---|---:|---:|---:|
| carries | 0 | 0 | 0 |
| measures | 0 | 12 | 0 |
| unrelated | 0 | 0 | 9 |

#### Dense Retrieval Evaluation

The existing all-MiniLM-L6-v2 dense retrieval method was evaluated separately using the saved sentence embeddings.

All eight reference development rankings were reproduced exactly before sealed retrieval evaluation.

The evaluation uses normalized embeddings and full-corpus similarity ranking.

| Metric | Development | Sealed |
|---|---:|---:|
| Total queries | 12 | 12 |
| Answerable queries evaluated | 8 | 8 |
| Hit@1 | 75% | 75% |
| Hit@3 | 100% | 100% |
| MRR@3 | 0.833333 | 0.854167 |

All eight answerable sealed queries retrieved acceptable evidence within the top three results.

The four unsupported sealed queries were processed, but unsupported-question rejection was not evaluated.

No retrieval index rebuilding or embedding model fine-tuning was performed.

#### Final Performance Comparison

| Metric | Development | Sealed |
|---|---:|---:|
| Relation accuracy | 100% | 100% |
| Macro F1 | 1.000000 | 0.666667 |
| Retrieval Hit@1 | 75% | 75% |
| Retrieval Hit@3 | 100% | 100% |
| Retrieval MRR@3 | 0.833333 | 0.854167 |

These results measure relation classification and evidence retrieval separately. They do not establish unrestricted end-to-end natural language question-answering accuracy.

#### Day 18 Reproducibility and Integrity

| Validation | Result |
|---|---|
| Frozen candidate asset integrity | 24/24 PASS |
| Sealed model partition checksum | PASS |
| Sealed query checksum | PASS |
| Retrieval index integrity | 7/7 PASS |
| Development retrieval ranking replay | 8/8 PASS |
| Final deliverable verification | 12/12 PASS |
| Post-evaluation asset changes | None |
| Model retraining | Not performed |
| Post-evaluation tuning | Not performed |
| Sealed relation evaluation | COMPLETED |
| Sealed retrieval evaluation | COMPLETED |

All four Day 18 technical tasks were completed successfully.

## Day 19 - Release Packaging and Reproducibility

### Release Candidate Configuration

| Parameter | Value |
| --- | --- |
| Candidate ID | P03_D18_final_v1 |
| Selected setting | B - Improved |
| Selected model | Linear baseline |
| Typed graph reasoning | Enabled |
| Evidence validation | Enabled |
| Semantic validation | Enabled |
| Alternative-path lookup | Enabled |
| Frozen assets | 24 |
| Model retraining | Not performed |
| Sealed test reevaluation | Not performed |

Frozen Git revision: `aa04d6d90c7aae1795033df83edb7d09dd714b3f`

### Release Inventory and Packaging

| Metric | Result |
| --- | --- |
| Release inventory records | 90 |
| Frozen asset verification | 24/24 PASS |
| Demonstration validation | 10/10 PASS |
| Standalone inference replay | 2/2 PASS |
| Known limitations documented | 16 |
| Required submission files | 19 |
| Verified submission files | 19/19 PASS |
| Missing submission files | 0 |

### Clean Environment Configuration

| Dependency | Installed Version |
| --- | --- |
| Python | 3.11.9 |
| NumPy | 2.4.6 |
| Pandas | 3.1.2 |
| Scikit-learn | 1.9.1 |
| SciPy | 1.17.1 |
| Joblib | 1.6.0 |
| JupyterLab | 4.7.0 |

The virtual environment was created without access to the existing environment's installed packages.

All required core dependencies were installed successfully using `requirements.txt`.

### Clean Environment Rehearsal Results

| Validation | Result |
| --- | --- |
| Fresh environment creation | PASS |
| System site packages | Disabled |
| Dependency installation | PASS |
| Dependency compatibility | PASS |
| Installation duration | 294.47 seconds |
| Inference execution duration | 1.82 seconds |
| Inference process exit code | 0 |
| Expected demonstration scenarios | 2 |
| Observed demonstration scenarios | 2 |
| Exact output agreement | 2/2 PASS |
| Complete output match | 100% |
| Post-replay frozen asset integrity | 24/24 PASS |

### Final Demonstration Results

| Record ID | Scenario | Observed Answer | Observed Status | Result |
| --- | --- | --- | --- | --- |
| D19_DEMO001 | Supported two-hop reasoning | ChaSTE | supported_candidate | PASS |
| D19_DEMO002 | Missing second edge | Insufficient evidence | insufficient_evidence | PASS |

#### Supported Two-Hop Demonstration

Question: Which instrument on Vikram measures lunar temperature?

Reasoning path:

Vikram → carries → ChaSTE → measures → Lunar temperature

| Parameter | Observation |
| --- | --- |
| Record ID | D19_DEMO001 |
| Answer | ChaSTE |
| First-hop edge | BE008 |
| Second-hop edge | BE002 |
| First evidence ID | SENT005 |
| Second evidence ID | SENT001 |
| Both source passages available | Yes |
| Validation | PASS |

The answer is supported by both graph relationships and their corresponding source evidence.

#### Missing Second-Edge Demonstration

| Parameter | Observation |
| --- | --- |
| Record ID | D19_DEMO002 |
| Removed edge | BE002 |
| Expected answer | Insufficient evidence |
| Observed answer | Insufficient evidence |
| Observed status | insufficient_evidence |
| Original graph preserved | Yes |
| Validation | PASS |

The required measurement relationship was removed from a temporary graph copy.

The pipeline correctly rejected the unsupported answer because no valid alternative evidence path remained available.

### Complete Supported Two-Hop Answer Coverage

| Metric | Result |
| --- | --- |
| Registered two-hop development questions | 4 |
| Complete supported answers | 4 |
| Supported answer fraction | 100% |

The numerator includes questions answered with both required graph relationships and their corresponding source evidence.

The denominator includes all four registered two-hop development questions, including incomplete or unanswered cases.

The demonstration records and sealed retrieval queries are excluded from this denominator.

Complete sealed two-hop evaluation remains unavailable.

### Day 19 Reproducibility and Integrity

| Validation | Result |
| --- | --- |
| Release inventory | COMPLETED WITH LIMITATIONS |
| README and model card | COMPLETED |
| Demonstration validation | 10/10 PASS |
| Standalone inference replay | 2/2 PASS |
| Clean-environment inference replay | 2/2 PASS |
| Frozen candidate asset integrity | 24/24 PASS |
| Final submission verification | 19/19 PASS |
| Model retraining | Not performed |
| Frozen candidate modification | None |
| Sealed test reevaluation | Not performed |
| UI clean-environment rehearsal | Not performed |
| Retrieval-index rebuilding | Not performed |
| Day 20 demonstration preparation | COMPLETED |

All four Day 19 technical tasks were completed successfully.

The final standalone inference candidate is ready for the Day 20 demonstration.

## Day 20 - Final Demonstration and Release Verification

### Acceptance Criteria Verification

| Acceptance ID | Requirement | Observed Result | Status |
| --- | --- | --- | --- |
| AC01 | Identify the instrument measuring lunar temperature | ChaSTE | PASS_WITH_LIMITATION |
| AC02 | Handle unavailable atmospheric pressure information | Insufficient evidence | PASS_WITH_LIMITATION |
| AC03 | Reject an invalid relationship direction | Invalid reverse relationship rejected | PASS_WITH_LIMITATION |

All three acceptance requirements were verified through structured backend inputs and graph-level validation.

The original natural-language question formats were not directly accepted by the restricted question parser.

These limitations were recorded in the acceptance evidence matrix.

### Final Demonstration Results

| Record ID | Scenario | Observed Answer | Result |
| --- | --- | --- | --- |
| D19_DEMO001 | Supported two-hop reasoning | ChaSTE | PASS |
| D19_DEMO002 | Missing second edge | Insufficient evidence | PASS |

#### Supported Two-Hop Demonstration

| Parameter | Value |
| --- | --- |
| Question | Which instrument on Vikram measures lunar temperature? |
| Answer | ChaSTE |
| First-hop relationship | Vikram carries ChaSTE |
| Second-hop relationship | ChaSTE measures lunar temperature |
| First-hop edge | BE008 |
| Second-hop edge | BE002 |
| First-hop evidence | SENT005 |
| Second-hop evidence | SENT001 |
| Path confidence | 0.7091 |
| Output status | supported_candidate |
| Validation | PASS |

Both graph relationships contain their corresponding supporting source passages.

#### Missing Second-Edge Demonstration

| Parameter | Value |
| --- | --- |
| Removed edge | BE002 |
| Observed answer | Insufficient evidence |
| Output status | insufficient_evidence |
| Returned evidence paths | 0 |
| Original graph modified | No |
| Validation | PASS |

The required second relationship was removed from a temporary graph copy.

The pipeline correctly rejected the unsupported answer because no valid alternative evidence path remained available.

### Complete Supported Two-Hop Answer Coverage

| Metric | Result |
| --- | --- |
| Registered two-hop development questions | 4 |
| Complete supported answers | 4 |
| Complete supported answer fraction | 100% |
| Demonstration validation | 10/10 PASS |
| Demonstration execution time | 2.64 seconds |

The numerator includes questions answered with both required graph relationships and their corresponding source evidence.

The denominator includes all four registered two-hop development questions, including incomplete or unanswered cases.

The demonstration scenarios and sealed retrieval queries are excluded from this denominator.

### Fresh Folder Replay

| Validation | Result |
| --- | --- |
| Temporary archive creation | PASS |
| Archive entries | 349 |
| Required execution files | 14/14 PASS |
| Fresh folder extraction | PASS |
| Standalone inference execution | PASS |
| Execution time | 2.81 seconds |
| Expected output agreement | Exact match |
| Demonstration replay | 2/2 PASS |
| Frozen candidate asset integrity | 24/24 PASS |
| Packaging errors | None observed |

The packaged project was extracted into a separate temporary folder and executed using the existing Python environment.

This verification complements the fresh Python environment rehearsal performed on Day 19.

### Final Archive Verification

| Parameter | Value |
| --- | --- |
| Archive filename | P03_Space_Mission_Knowledge_Graph_Final_Release.zip |
| Archive size | 2,762,322 bytes |
| Archive entries | 358 |
| Required release files | 33/33 PASS |
| Missing required files | 0 |
| Corrupted archive entries | 0 |
| Archived revision verification | PASS |
| Frozen asset integrity | 24/24 PASS |
| Final archive replay | 2/2 PASS |
| Expected output agreement | Exact match |
| Release tag | P03-v1.0.0 |
| Release tag revision verification | PASS |

**Release revision:**

`11f0de398c9164e569c18f999a8a54020c87246d`

**Archive SHA-256:**

`e1c017039bb59f82c4d350be44e6ec29b1356f8a7f216719fc17931a6532f01a`

The release tag identifies the exact source revision used to generate the final archive.

Final archive verification evidence and the submission record were committed separately to preserve the verified archive checksum.

### Final Project Performance

| Metric | Result |
| --- | --- |
| Development relation accuracy | 26/26 (100%) |
| Development macro F1 | 1.000000 |
| Sealed relation accuracy | 21/21 (100%) |
| Sealed macro F1 | 0.666667 |
| Sealed weighted F1 | 1.000000 |
| Complete supported two-hop development answers | 4/4 (100%) |
| Development dense retrieval Hit@3 | 100% |
| Sealed dense retrieval Hit@3 | 100% |
| Missing-second-edge regression | 6/6 PASS |
| Final demonstration validation | 10/10 PASS |
| Fresh folder replay | 2/2 PASS |
| Final archive replay | 2/2 PASS |
| Frozen candidate asset integrity | 24/24 PASS |
| UI backend smoke tests | 12/12 PASS |

The relation classification and retrieval metrics represent separate evaluation tasks.

The reported results apply only to the evaluated cohorts and do not establish unrestricted end-to-end natural-language question-answering accuracy.

### Day 20 Completion Status

| Task | Status |
| --- | --- |
| Task 1 - Acceptance criteria verification | Completed with documented limitations |
| Task 2 - Final demonstration | PASS |
| Task 3 - Fresh folder replay | PASS |
| Task 4 - Final release preparation | PASS |
| Additional UI backend verification | 12/12 PASS |
| Model retraining | Not performed |
| Frozen candidate modification | None |
| Sealed test reevaluation | Not performed |
| Final release archive | Verified |
| GitHub release tag | Pushed |
| Final submission | Pending confirmation |

All four assigned technical tasks were completed successfully.

The final project archive is verified and ready for submission.

## Key Project Artifacts

| Artifact | Purpose |
| --- | --- |
| Output/graph_schema.md | Graph schema and relation definitions |
| Output/cards.jsonl | Source-linked fact sentences |
| Output/candidate_pairs.csv | Annotated relation candidates |
| Output/alias_dictionary.csv | Entity aliases and abbreviations |
| Output/pair_features.csv | Relation extraction features |
| Output/evidence_map.csv | Source-linked entity evidence |
| Output/feature_snapshot.json | Feature dataset fingerprints |
| Output/split_ids.csv | Frozen mission-family assignments |
| Output/dev_queries.csv | Development evaluation questions |
| Output/dev_rankings.csv | Top-three retrieval rankings |
| Output/graph_leakage_audit.json | Leakage audit findings |
| Output/sealed_manifest.json | Sealed evaluation metadata |
| Output/split_index.json | Primary Day 9 deliverable |
| Output/day8_run_log.md | Day 8 implementation log |
| Output/day_09_run_log.md | Day 9 implementation log |
| Output/model_train.csv | Frozen model training partition |
| Output/model_dev.csv | Frozen model development partition |
| Output/experiment_spec.json | Baseline experiment specification |
| Output/metrics.csv | Baseline evaluation metrics |
| Output/linear_predictions.csv | Linear development predictions |
| Output/model/baseline_weights.npz | Saved linear model weights |
| Output/model/preprocessing.json | Training-fitted preprocessing |
| Output/model/load_baseline.py | Reusable baseline model loader |
| Output/baseline_edges.csv | Primary Day 10 deliverable |
| Output/day11_handoff.json | Day 10 to Day 11 handoff |
| Output/day11_baseline_replay.csv | Baseline replay verification |
| Output/neural_model/neural_weights.npz | Saved neural model weights |
| Output/neural_model/preprocessing.json | Preserved preprocessing |
| Output/neural_model/config.json | Neural model configuration |
| Output/neural_model/load_neural.py | Reusable neural model loader |
| Output/neural_predictions.csv | Neural development predictions |
| Output/neural_scores.csv | Neural evaluation metrics |
| Output/neural_training_history.csv | Neural training loss history |
| Output/paired_predictions.csv | Aligned model predictions |
| Output/model_comparison.csv | Overall model comparison |
| Output/relation_comparison.csv | Relation-wise comparison |
| Output/neural_error_analysis.csv | Analysed prediction errors |
| Output/graph_comparison.csv | Exact directed triple evaluation |
| Output/neural_edge_traceability.csv | Subject and object evidence verification |
| Output/day11_neural_replay.csv | Neural model replay verification |
| Output/neural_edges.csv | Primary Day 11 deliverable |
| Output/day11_run_log.md | Day 11 implementation log |
| Output/day12_handoff.json | Day 11 to Day 12 handoff |
| Output/day12_handoff.md | Human-readable project handoff |
| src/inference_contract.py | Reusable input and output contract |
| src/run_inference.py | Integrated inference entry point |
| Output/day13_inference_contract.json | Inference contract specification |
| Output/day13_input_validation.csv | Input validation results |
| Output/day13_task1_summary.json | Input contract validation summary |
| Output/day13_demo_input.json | Example inference input |
| Output/day13_demo_output.json | Evidence-backed inference response |
| Output/day13_dev_inference_summary.csv | Development inference results |
| Output/day13_task2_summary.json | Pipeline integration summary |
| Output/day13_trace_inputs.jsonl | Execution trace inputs |
| Output/day13_trace_responses.jsonl | Execution trace responses |
| Output/day13_execution_trace.csv | Pipeline execution trace records |
| Output/day13_missing_field_input.json | Missing-field validation input |
| Output/day13_missing_field_output.json | Missing-field CLI response |
| Output/day13_trace_validation.csv | Inference scenario validation |
| Output/day13_task3_summary.json | Execution tracing summary |
| Output/examples.jsonl | Primary Day 13 example deliverable |
| Output/run_day13_pipeline.py | Standalone inference replay script |
| Output/day13_replay_results.jsonl | Independent replay results |
| Output/day13_replay_validation.csv | Exact output comparison |
| Output/day13_reproducibility_manifest.json | Implementation fingerprints and run commands |
| Output/day13_task4_summary.json | Final reproducibility summary |
| Output/day13_run_log.md | Day 13 implementation log |
| Output/day14_failure_spec.json | Selected failure scenarios and expected behaviour |
| Output/day14_task1_summary.json | Failure identification results |
| Output/day14_failure_log.csv | Structured failure records and reasons |
| Output/day14_task2_summary.json | Evidence guard implementation results |
| Output/day14_controlled_evaluation.csv | Controlled failure evaluation results |
| Output/day14_dev_evaluation.csv | Development evaluation results |
| Output/day14_dev_responses.jsonl | Development inference responses |
| Output/day14_task3_summary.json | Failure handling evaluation summary |
| Output/day14_decision_rule.json | Evidence validation and response decision rules |
| Output/regression_cases.csv | Nine reusable regression test cases |
| Output/run_day14_regression.py | Standalone regression replay script |
| Output/day14_regression_results.jsonl | Regression replay results |
| Output/day14_handoff.json | Reproducibility and implementation handoff |
| Output/day14_run_log.md | Day 14 implementation and validation log |
| Output/run_day15_replay.py | Reusable fresh-process replay runner |
| Output/day15_asset_inventory.csv | Fitted and supporting asset inventory |
| Output/day15_replay_inputs.jsonl | Representative replay inputs |
| Output/day15_replay_outputs.jsonl | Fresh-process replay responses |
| Output/day15_replay_comparison.csv | Expected and observed output comparison |
| Output/day15_replay_metrics.json | Controlled replay evaluation metrics |
| Output/day15_reproducibility.json | Deterministic replay verification |
| Output/day15_checkpoint_inventory.csv | Frozen checkpoint artifact inventory |
| Output/day15_sealed_integrity.json | Sealed test integrity verification |
| Output/day15_open_limitations.csv | Remaining project limitations |
| Output/week3_manifest.md | Week 3 checkpoint manifest |
| Output/day15_handoff.json | Day 16 handoff |
| Output/day15_final_run_log.md | Completed Day 15 execution log |
| Practice/day15_workbook.ipynb | Day 15 practice workbook |
| Practice/day15_workbook.ipynb | Day 15 practice workbook |
| Practice/day16_workbook.ipynb | Day 16 executed practice and implementation notebook |
| Output/day16_evaluation_contract.json | Locked evaluation metrics, denominators and fingerprints |
| Output/day16_comparison_cohort.csv | Frozen development comparison records |
| Output/day16_cohort_validation.csv | Cohort and split validation results |
| Output/day16_two_hop_cohort.csv | Locked structured two-hop questions |
| Output/day16_task1_summary.json | Evaluation cohort validation summary |
| Output/day16_checkpoint_validation.csv | Frozen checkpoint artifact verification |
| Output/benchmark.csv | Primary Day 16 benchmark deliverable |
| Output/day16_paired_predictions.csv | Record-level paired prediction comparison |
| Output/day16_relation_benchmark.csv | Relation classification evaluation |
| Output/day16_class_benchmark.csv | Class-level precision, recall and F1 |
| Output/day16_triple_benchmark.csv | Exact directed triple evaluation |
| Output/day16_question_benchmark.csv | Structured two-hop question evaluation |
| Output/day16_candidate_accepted_edges.csv | Accepted candidate graph relationships |
| Output/day16_candidate_rejected_edges.csv | Rejected candidate graph relationships |
| Output/day16_baseline_reproduction.csv | Original baseline metric verification |
| Output/day16_retrieval_reference.csv | Historical retrieval metric verification |
| Output/day16_candidate_responses.jsonl | Candidate development inference responses |
| Output/day16_task2_validation.csv | Paired benchmark validation results |
| Output/day16_task2_summary.json | Benchmark execution summary |
| Output/day16_group_benchmark.csv | Relation group performance comparison |
| Output/day16_disagreements.csv | Prediction disagreement records |
| Output/day16_failure_context.csv | Related records from the failure source passage |
| Output/day16_failure_analysis.csv | Detailed semantic failure analysis |
| Output/day16_failure_diagnosis.json | Structured diagnosis of P104 |
| Output/day16_task3_validation.csv | Group-wise evaluation validation |
| Output/day16_task3_summary.json | Failure diagnosis summary |
| Output/day16_group_counts.csv | Final group counts and associated record IDs |
| Output/day16_failure_notes.md | Highest-priority failure and proposed improvement |
| Output/day16_sealed_integrity.json | Sealed file checksum verification |
| Output/day16_final_input_validation.csv | Final frozen input integrity verification |
| Output/day16_demo_outputs.jsonl | Fresh-process demonstration outputs |
| Output/day16_demo_validation.csv | Frozen demonstration reproducibility results |
| Output/day16_two_hop_metric.json | Two-hop metric definition and denominator |
| Output/day16_run_log.md | Execution commands, results and observations |
| Output/day16_handoff.json | Day 17 handoff and artifact fingerprints |
| Output/day16_task4_validation.csv | Final benchmark and handoff validation |
| Output/day16_summary.json | Consolidated Day 16 completion summary |
| Output/day14_demo_results.jsonl | Day 14 controlled demonstration results |
| Output/day15_demo_outputs.jsonl | Day 15 frozen demonstration results |
| Practice/day17_workbook.ipynb | Day 17 executed practice and implementation notebook |
| src/stress_transform.py | Reusable missing-second-edge transformation |
| Output/day17_stress_spec.json | Stress condition and experiment specification |
| Output/stress_pairs.csv | Primary Day 17 paired stress-test deliverable |
| Output/day17_paired_responses.jsonl | Original and disturbed inference responses |
| Output/day17_stress_metrics.json | Stress-test evaluation metrics |
| Output/day17_stress_analysis.csv | Individual stress-case analysis |
| Output/day17_limitations.csv | Remaining technical limitations |
| Output/day17_correction_proposal.json | Proposed correction and measurable success conditions |
| Output/day17_sealed_integrity.json | Sealed query checksum verification |
| Output/day17_run_log.md | Execution commands, results and reproducibility log |
| `Practice/day18_workbook.ipynb` | Day 18 practice and implementation notebook |
| `src/semantic_guard.py` | Reusable clause-level semantic validation |
| `src/final_pipeline.py` | Improved inference pipeline |
| `src/final_evaluation.py` | Reusable partition-level evaluation |
| `Output/day18_improvement_spec.json` | Selected improvement and acceptance criteria |
| `Output/day18_task1_summary.json` | Improvement selection summary |
| `Output/day18_relation_comparison.csv` | Original and improved relation comparison |
| `Output/day18_development_metrics.csv` | Development performance metrics |
| `Output/day18_semantic_audit.csv` | Semantic validation audit |
| `Output/day18_two_hop_results.csv` | Development two-hop evaluation |
| `Output/day18_stress_regression.csv` | Stress regression results |
| `Output/day18_final_accepted_edges.csv` | Final accepted development relationships |
| `Output/day18_final_rejected_edges.csv` | Final rejected development relationships |
| `Output/day18_final_candidate.json` | Frozen final candidate configuration |
| `Output/day18_final_metrics.csv` | Final relation evaluation metrics |
| `Output/day18_final_retrieval_metrics.csv` | Development and sealed retrieval metrics |
| `Output/day18_sealed_class_report.csv` | Aggregate sealed classification report |
| `Output/day18_sealed_confusion_matrix.csv` | Sealed evaluation confusion matrix |
| `Output/day18_sealed_execution.json` | Sealed relation evaluation execution record |
| `Output/day18_sealed_retrieval_execution.json` | Sealed retrieval evaluation execution record |
| `Output/day18_final_summary.json` | Consolidated final evaluation summary |
| `Output/day18_final_summary.json` | Consolidated final evaluation summary |
| `Practice/day19_workbook.ipynb` | Day 19 practice and implementation notebook |
| `Output/day19_release_inventory.csv` | Release inventory of code, dependencies and assets |
| `Output/day19_task1_summary.json` | Release inventory summary |
| `Output/model_card.md` | Final model documentation |
| `Output/day19_release_README.md` | Release setup and execution instructions |
| `Output/day19_sample_input.json` | Demonstration sample inputs |
| `Output/day19_expected_output.json` | Saved expected demonstration outputs |
| `Output/day19_demo_validation.csv` | Demonstration validation results |
| `Output/run_day19_release.py` | Reusable standalone release inference script |
| `Output/day19_task2_summary.json` | Release documentation and replay summary |
| `Output/day19_clean_observed_output.json` | Clean-environment inference outputs |
| `Output/day19_clean_comparison.csv` | Expected and observed output comparison |
| `Output/day19_clean_requirements.txt` | Exact installed dependency versions |
| `Output/day19_post_replay_integrity.csv` | Post-replay frozen asset verification |
| `Output/day19_clean_run_log.md` | Clean-environment rehearsal log |
| `Output/day19_task3_summary.json` | Clean-environment verification summary |
| `Output/day19_known_limitations.md` | Known limitations and future improvements |
| `Output/day20_demo_script.md` | Day 20 demonstration instructions |
| `Output/release_candidate.md` | Primary Day 19 release candidate deliverable |
| `Output/day19_run_log.md` | Completed Day 19 implementation log |
| `Output/day19_submission_manifest.csv` | Submission artifact verification and fingerprints |
| `Output/day19_final_summary.json` | Consolidated Day 19 completion summary |
| `Output/day19_final_summary.json` | Consolidated Day 19 completion summary |
| `Practice/day20_workbook.ipynb` | Day 20 practice and final release verification notebook |
| `Output/day20_acceptance_evidence.csv` | Original acceptance criteria verification matrix |
| `Output/day20_acceptance_details.json` | Detailed acceptance case observations |
| `Output/day20_task1_summary.json` | Acceptance verification summary |
| `Output/day20_demo_output.json` | Final demonstration inference outputs |
| `Output/day20_demo_validation.csv` | Final demonstration validation results |
| `Output/day20_task2_summary.json` | Final demonstration summary |
| `Output/day20_package_checks.csv` | Fresh archive packaging verification |
| `Output/day20_fresh_comparison.csv` | Expected and observed fresh folder outputs |
| `Output/day20_fresh_integrity.csv` | Fresh folder frozen asset verification |
| `Output/day20_fresh_observed.json` | Fresh folder inference outputs |
| `Output/day20_fresh_run_log.md` | Fresh folder execution log |
| `Output/day20_task3_summary.json` | Fresh folder replay summary |
| `Output/day20_final_file_checks.csv` | Required final release file verification |
| `Output/day20_release_preparation.json` | Final release preparation details |
| `Output/day20_final_release_notes.md` | Final release documentation |
| `Output/day20_final_replay_observed.json` | Final archive inference outputs |
| `Output/day20_submission_record.md` | Release revision and submission record |
| `Output/day20_task4_summary.json` | Final release verification summary |
| `Output/P03_Space_Mission_Knowledge_Graph_Final_Release.zip` | Verified final project archive |

## Sealed Evaluation

The sealed evaluation contains 12 questions and 21 candidate relation pairs from the held-out Aditya-L1 mission family.

Private evaluation files are maintained outside the working repository. Their revision, counts and SHA-256 fingerprints are recorded in `Output/sealed_manifest.json`.

Sealed questions and judgments must not be used for training, retrieval tuning or prompt construction.

During Days 9–17, the sealed evaluation data was protected from model selection and development evaluation.

On Day 18, the improved final candidate was selected using development data and frozen before sealed evaluation.

The frozen candidate was evaluated on all 21 sealed relation pairs without model retraining or decision-rule modification.

### Sealed Evaluation Results

| Metric | Result |
|---|---:|
| Relation pairs evaluated | 21 |
| Correct predictions | 21 |
| Relation accuracy | 100% |
| Macro F1 | 0.666667 |
| Weighted F1 | 1.000000 |
| Total retrieval queries | 12 |
| Answerable retrieval queries evaluated | 8 |
| Retrieval Hit@1 | 75% |
| Retrieval Hit@3 | 100% |
| Retrieval MRR@3 | 0.854167 |

The sealed partition contains no `carries` examples. Complete sealed two-hop answering and unsupported-question rejection remain unevaluated.

The existing dense retrieval method was evaluated separately without rebuilding the index or fine-tuning the embedding model.

Post-evaluation verification confirmed that the original sealed query and model partition SHA-256 fingerprints remained unchanged.

All frozen candidate asset fingerprints and retrieval index checksums were verified successfully.

Individual sealed predictions and ground-truth labels are retained locally and excluded from Git tracking. Aggregate evaluation metrics and execution records are available in the repository.

No post-evaluation tuning was performed.

**Sealed relation evaluation: COMPLETED**

**Sealed retrieval evaluation: COMPLETED**

## Limitations

- The relation models were trained using only 73 candidate pairs.
- Development evaluation covers a single mission family with 26 relation pairs.
- Sealed relation evaluation covers a single held-out mission family with 21 relation pairs.
- The sealed partition contains no `carries` examples.
- Complete sealed two-hop evaluation is unavailable.
- Unsupported-question rejection was not evaluated on sealed queries.
- Private sealed semantic review remains unconfirmed.
- Predicted-graph leakage verification remains pending.
- Upstream annotation independence is not fully verified.
- Original candidate-pair data contains held-out annotations.
- Evidence validation depends on annotated candidate-pair membership.
- Training-only TF-IDF may miss unseen mission-specific terms.
- Binary bag-of-words features discard word order.
- The pretrained embedding model revision is not pinned.
- Detailed raw-source verification remains pending.
- The neural model shows possible overfitting and does not outperform the linear baseline overall.
- High prediction confidence does not guarantee semantic correctness.
- Source traceability does not independently guarantee semantic correctness.
- The P104 semantic relation error was corrected on Day 18 using clause-level semantic validation.
- Clause-level semantic validation remains heuristic-based and may reject valid cross-clause relationships.
- Individual feature contributions to the original P104 failure have not been experimentally isolated.
- Predicted graph relationships require further semantic review.
- Two-hop evaluation uses manually structured query inputs with predefined observable targets.
- Only four structured development two-hop questions were evaluated.
- The natural language interface supports defined question patterns rather than unrestricted conversational queries.
- Retrieval success does not independently establish final answer correctness.
- The six controlled stress cases cover only missing-second-edge disturbances.
- Controlled stress-test success does not establish robustness against all possible graph disturbances.
- Exact historical replay validation is limited to three saved inference scenarios.
- The final standalone inference candidate was successfully verified in a fresh Python virtual environment on Day 19 using the existing repository and saved assets.
- Fresh GitHub clone execution and clean-environment UI verification were successfully completed on 17 December 2026. Retrieval-index rebuilding was outside the verification scope.
- Clean-environment replay validation covers two representative demonstration scenarios.
- The standalone Day 19 rehearsal did not include UI execution. A separate fresh-clone rehearsal successfully verified the interactive UI. Retrieval-index rebuilding remains outside the rehearsal scope.
- Source redistribution permissions remain unverified.
- No explicit project license was identified.
- Integration of the frozen final candidate with the existing user interface has been successfully verified through 12 automated backend tests and six manual UI checks.
- Sealed integrity verification depends on the original external sealed evaluation files.
- Generalization to arbitrary unseen mission families remains unverified.
- The reported 100% relation accuracy applies only to the evaluated development and sealed cohorts and does not establish unrestricted end-to-end question-answering accuracy.
- The original Day 6 natural-language acceptance questions were not directly supported by the restricted question parser.
- Acceptance requirements were verified using structured backend inputs and graph-level validation.
- Final archive replay validation covers two representative demonstration scenarios.
- Day 20 fresh folder replay reused the existing Python environment.
- Final archive replay focused on standalone inference rather than complete visual UI verification.
- All 12 UI backend smoke tests passed after final release preparation.

## Final Project Status

The Space Mission Knowledge Graph project has completed all assigned technical implementation and final release preparation tasks from Day 6 to Day 20.

### Final Implementation

The selected final candidate is P03_D18_final_v1 using the linear baseline with:

- Training-fitted feature preprocessing.
- Typed graph reasoning.
- Evidence validation.
- Relation-aware clause-level semantic validation.
- Alternative evidence-path recovery.
- Insufficient-evidence handling.
- Structured inference input and output.
- Interactive Streamlit user interface.

### Final Achievements

- Development relation accuracy: 100% (26/26).
- Sealed relation accuracy: 100% (21/21).
- Development macro F1: 1.000000.
- Sealed macro F1: 0.666667.
- Complete supported two-hop development answers: 4/4.
- Development and sealed dense retrieval Hit@3: 100% for answerable queries.
- Missing-second-edge stress regression: 6/6 PASS.
- Final demonstration validation: 10/10 PASS.
- Fresh GitHub clone verification: PASS.
- Clean-environment standalone inference: 2/2 PASS.
- Clean-environment UI execution: PASS.
- Fresh-clone manual UI verification: 6/6 PASS.
- Day 20 UI backend smoke tests: 12/12 PASS.
- Fresh folder replay: 2/2 PASS.
- Final archive replay: 2/2 PASS.
- Frozen candidate asset integrity: 24/24 PASS.
- Final required release files: 33/33 PASS.

### Final Release

| Parameter | Value |
| --- | --- |
| Project ID | P03 |
| Final candidate | P03_D18_final_v1 |
| Selected setting | B - Improved |
| Selected model | Linear baseline |
| Release tag | P03-v1.0.0 |
| Release revision | 11f0de398c9164e569c18f999a8a54020c87246d |
| Final archive | P03_Space_Mission_Knowledge_Graph_Final_Release.zip |
| Archive verification | PASS |
| GitHub release preparation | Completed |
| Technical implementation | Completed |
| Submission status | Ready for submission |

### Final Conclusion

The final Space Mission Knowledge Graph combines machine learning-based relation extraction with evidence-backed graph reasoning to produce supported answers about spacecraft, instruments and scientific observables.

The system successfully demonstrates complete two-hop reasoning and safe insufficient-evidence handling when required graph relationships are unavailable.

The frozen candidate was successfully verified through standalone execution, fresh environment rehearsal, fresh folder replay, final archive replay and UI integration testing.

All 24 frozen candidate assets remained unchanged.

No model retraining, post-evaluation tuning or sealed test reevaluation was performed during final release preparation.

The final project archive, release tag, execution instructions, evaluation results and supporting verification evidence are available in the project repository.

The project is technically complete within the documented scope and ready for final review and submission.

**Final Release Status: VERIFIED AND READY FOR SUBMISSION**

- Actual final submission location and date remain pending confirmation.

