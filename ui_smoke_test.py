"""Run from the project root against the actual saved Day 17 model."""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))
from run_inference import initialize_pipeline, run_inference
from ui_query import parse_ui_question, requires_review

p = initialize_pipeline(ROOT)

def query(question):
    record = parse_ui_question(question, p, ROOT)
    return run_inference(record, p["adjacency"], p["card_index"], p["entity_names"])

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
        assert r["paths"] and all(len(path["evidence"]) == 2 for path in r["paths"])
    print("PASS:", question, "->", r["answer"])

for q in ["What is the population of Mars?", "What does APXS carried by Pragyan measure hydrogen?",
          "Which instrument on Vikram measures lunar temperature and unknown substance?"]:
    try:
        query(q)
    except ValueError:
        print("PASS: Unsupported question rejected:", q)
    else:
        raise AssertionError("Unsupported question was accepted: " + q)

r = query("What does ChaSTE carried by Vikram measure?")
assert requires_review(r), "Expected frozen P104 regression to be flagged."
print("PASS: Known P104 error marked for review (raw output unchanged).")
print("UI backend smoke tests: 9/9 PASS")
