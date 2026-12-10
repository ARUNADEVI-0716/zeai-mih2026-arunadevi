# P03 - Day 14 Regression Runner

import argparse
import copy
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

sys.path.insert(0, str(ROOT / "src"))

from run_inference import initialize_pipeline, run_inference
from graph_reasoning import build_adjacency


def replay_cases(cases_path):

    pipeline = initialize_pipeline(ROOT)

    results = []

    with cases_path.open(
        encoding="utf-8", newline=""
    ) as file:

        cases = list(csv.DictReader(file))

    for case in cases:

        record = json.loads(case["input_json"])
        overrides = json.loads(case["override_json"])

        card_index = copy.deepcopy(
            pipeline["card_index"]
        )

        edges = copy.deepcopy(
            pipeline["accepted_edges"]
        )

        remove_edges = set(
            overrides.get("remove_edge_ids", [])
        )

        if remove_edges:

            edges = [
                edge for edge in edges
                if edge["edge_id"] not in remove_edges
            ]

            adjacency, _, _ = build_adjacency(
                edges,
                card_index=card_index
            )

        else:
            adjacency = pipeline["adjacency"]

        for sentence_id in overrides.get(
            "remove_sentence_ids", []
        ):
            del card_index[sentence_id]

        for change in overrides.get("clear_fields", []):

            card_index[
                change["sentence_id"]
            ][change["field"]] = ""

        response = run_inference(
            record,
            adjacency,
            card_index,
            pipeline["entity_names"]
        )

        complete_evidence = bool(response["paths"]) and all(
            len(path["evidence"]) == 2
            and {e["hop"] for e in path["evidence"]} == {1, 2}
            and all(
                e["passage"].strip()
                and e["source_url"].strip()
                for e in path["evidence"]
            )
            for path in response["paths"]
        )

        expected_complete = (
            case["expected_complete_evidence"].lower() == "true"
        )

        no_partial_evidence = (
            response["status"] == "supported_candidate"
            or (
                response["paths"] == []
                and response["evidence_ids"] == []
            )
        )

        passed = (
            response["record_id"] == case["record_id"]
            and response["status"] == case["expected_status"]
            and response["answer"] == json.loads(
                case["expected_answer_json"]
            )
            and complete_evidence == expected_complete
            and no_partial_evidence
        )

        results.append({
            "record_id": case["record_id"],
            "scenario": case["scenario"],
            "expected_status": case["expected_status"],
            "observed_status": response["status"],
            "complete_two_hop_evidence": complete_evidence,
            "failure_reason": response["error"],
            "validation": "PASS" if passed else "FAIL"
        })

    return results


def main():

    parser = argparse.ArgumentParser()

    parser.add_argument("--cases", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)

    args = parser.parse_args()

    results = replay_cases(args.cases)

    with args.output.open("w", encoding="utf-8") as file:

        for result in results:

            file.write(
                json.dumps(result, ensure_ascii=False) + "\n"
            )

            print(
                result["record_id"],
                result["scenario"],
                result["validation"]
            )

    passed = sum(
        result["validation"] == "PASS"
        for result in results
    )

    print(f"Regression replay: {passed}/{len(results)} PASS")

    if not results or passed != len(results):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
