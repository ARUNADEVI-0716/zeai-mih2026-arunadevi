'''Validate the UI against the frozen Day 18 final candidate.'''
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))

from final_pipeline import initialize_final_pipeline, run_final_inference
from ui_query import parse_ui_question, requires_review, graph_payload

p = initialize_final_pipeline(ROOT)

def query(question):
    record = parse_ui_question(question, p, ROOT)
    return run_final_inference(record, p)

passed = 0

tests = [
    ("What does APXS carried by Pragyan measure?", "supported_candidate", "Elemental composition"),
    ("What does ILSA carried by Vikram measure?", "supported_candidate", "Seismicity"),
    ("What does LIBS carried by Pragyan measure?", "supported_candidate", "Elemental composition"),
    ("Which instrument on Vikram measures lunar temperature?", "supported_candidate", "ChaSTE"),
    ("What does APXS carried by Vikram measure?", "insufficient_evidence", "Insufficient evidence"),
]

for question, status, answer in tests:
    r = query(question)
    assert r["status"] == status and r["answer"] == answer, (question, r)

    if status == "supported_candidate":
        assert r["paths"]
        assert all(len(path["evidence"]) == 2 for path in r["paths"])

    passed += 1
    print("PASS:", question, "->", r["answer"])

for q in [
    "What is the population of Mars?",
    "What does APXS carried by Pragyan measure hydrogen?",
    "Which instrument on Vikram measures lunar temperature and unknown substance?"
]:
    try:
        query(q)
    except ValueError:
        passed += 1
        print("PASS: Unsupported question rejected:", q)
    else:
        raise AssertionError("Unsupported question was accepted: " + q)

# Verify the corrected P104 relationship.
r = query("What does ChaSTE carried by Vikram measure?")

assert r["status"] == "supported_candidate", r
assert "thermal conductivity" in r["answer"].lower(), r
assert "temperature" in r["answer"].lower(), r
assert "seismicity" not in r["answer"].lower(), r
assert not requires_review(r)
assert r["paths"]
assert all(len(path["evidence"]) == 2 for path in r["paths"])

passed += 1
print("PASS: P104 corrected:", r["answer"])

# Verify reverse reasoning after semantic correction.
r = query("Which instrument on Vikram measures seismicity?")

assert r["status"] == "supported_candidate", r
assert r["answer"] == "ILSA", r
assert not requires_review(r)

passed += 1
print("PASS: Correct seismicity instrument:", r["answer"])

# Verify final candidate configuration.
assert p["selected_setting"] == "B"
assert p["semantic_guard_enabled"] is True

passed += 1
print("PASS: Final candidate B with semantic validation enabled")

# Verify the graph exposed to the UI.
graph = graph_payload(p)

assert graph["counts"]["accepted"] == 15
assert graph["counts"]["rejected"] == 3
assert not any(
    edge["pair_id"] == "P104" or edge["edge_id"] == "BE014"
    for edge in graph["edges"]
)

passed += 1
print("PASS: Final UI graph contains 15 accepted edges")
print("UI backend smoke tests:", str(passed) + "/12 PASS")
