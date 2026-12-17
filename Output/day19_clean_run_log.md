# Day 19 — Clean Environment Rehearsal Log

Project: P03 Space Mission Knowledge Graph
Candidate: P03_D18_final_v1
Selected setting: B - Improved

## Environment creation

Command:
python -m venv <temporary_environment>

Exit code: 0
System site packages: Disabled
Initial packages: pip and setuptools
Status: PASS

## Dependency installation

Command:
python -m pip install -r requirements.txt

Exit code: 0
Installation duration: 294.47 seconds
Status: PASS

## Installed environment

Python: 3.11.9
NumPy: 2.4.6
Pandas: 3.1.2
Scikit-learn: 1.9.1
SciPy: 1.17.1
Joblib: 1.6.0
JupyterLab: 4.7.0
Environment: C:\Users\cs212\AppData\Local\Temp\astra_kg_day19_5j9hkc_k\venv


## Dependency compatibility

No broken requirements found.


Status: PASS

## Inference command

python Output/run_day19_release.py --input Output/day19_sample_input.json --output Output/day19_observed_output.json

The rehearsal used the temporary environment's Python
executable and a temporary output location.

## Observed results

Scenario: normal_two_hop
Status: supported_candidate
Answer: ChaSTE

Scenario: missing_second_edge
Status: insufficient_evidence
Answer: Insufficient evidence

Saved: C:\Users\cs212\AppData\Local\Temp\astra_kg_day19_5j9hkc_k\day19_observed_output.json


Process exit code: 0
Execution duration: 1.82 seconds

## Record-level comparison

D19_DEMO001:
- Scenario: Normal two-hop inference
- Expected answer: ChaSTE
- Observed answer: ChaSTE
- Status: supported_candidate
- Both source passages preserved: Yes
- Exact match: PASS

D19_DEMO002:
- Scenario: Missing second edge
- Removed edge: BE002
- Expected answer: Insufficient evidence
- Observed answer: Insufficient evidence
- Status: insufficient_evidence
- Exact match: PASS

## Reproducibility verification

Expected scenarios: 2
Observed scenarios: 2
Exact matches: 2
Complete output match: True

Frozen asset integrity: 24/24 PASS
Model retrained: No
Frozen candidate modified: No
Sealed test rerun: No

## Interpretation

The documented core dependencies are sufficient to
execute the packaged standalone inference pipeline
in a fresh Python 3.11.9 environment.

Both demonstration scenarios reproduced their saved
expected outputs exactly, including source evidence.

The optional Streamlit interface and retrieval-index
rebuilding were outside this rehearsal scope.

Final rehearsal status: PASS
