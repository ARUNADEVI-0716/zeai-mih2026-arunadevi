import argparse
import copy
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

sys.path.insert(0, str(ROOT / "src"))

from run_inference import (
    initialize_pipeline,
    run_inference
)

from graph_reasoning import build_adjacency


def replay_case(case):

    pipeline = initialize_pipeline(ROOT)

    record = copy.deepcopy(case["input"])
    overrides = case.get("overrides", {})

    original_edges = copy.deepcopy(
        pipeline["accepted_edges"]
    )

    original_cards = copy.deepcopy(
        pipeline["card_index"]
    )

    edges = copy.deepcopy(original_edges)
    card_index = copy.deepcopy(original_cards)

    remove_edges = set(
        overrides.get("remove_edge_ids", [])
    )

    available_edges = {
        edge["edge_id"] for edge in edges
    }

    assert remove_edges <= available_edges

    if remove_edges:

        edges = [
            edge for edge in edges
            if edge["edge_id"] not in remove_edges
        ]

        adjacency, accepted, rejected = build_adjacency(
            edges,
            card_index=card_index
        )

        assert not rejected

        assert len(accepted) == (
            len(original_edges) - len(remove_edges)
        )

    else:

        adjacency = pipeline["adjacency"]

    for sentence_id in overrides.get(
        "remove_sentence_ids", []
    ):

        assert sentence_id in card_index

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

    assert pipeline["accepted_edges"] == original_edges
    assert pipeline["card_index"] == original_cards

    return {
        "record_id": case["record_id"],
        "scenario": case["scenario"],
        "overrides": overrides,
        "actual_output": response,
        "pipeline_summary": {
            "candidate_count": pipeline["candidate_count"],
            "predicted_edge_count": pipeline["predicted_edge_count"],
            "accepted_edge_count": len(original_edges),
            "rejected_edge_count": len(
                pipeline["rejected_edges"]
            )
        },
        "original_graph_preserved": True
    }


def main():

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--inputs",
        required=True,
        type=Path
    )

    parser.add_argument(
        "--output",
        required=True,
        type=Path
    )

    args = parser.parse_args()

    cases = [
        json.loads(line)
        for line in args.inputs.read_text(
            encoding="utf-8"
        ).splitlines()
        if line.strip()
    ]

    assert len(cases) == 3

    results = []

    for case in cases:

        result = replay_case(case)

        results.append(result)

        response = result["actual_output"]

        print("Record ID:", result["record_id"])
        print("Scenario:", result["scenario"])
        print("Status:", response["status"])
        print("Answer:", response["answer"])
        print("Evidence IDs:", response["evidence_ids"])
        print("-" * 50)

    args.output.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    args.output.write_text(
        "\n".join(
            json.dumps(result, ensure_ascii=False)
            for result in results
        ) + "\n",
        encoding="utf-8"
    )

    print("Records replayed:", len(results))
    print("Fresh-process execution: COMPLETE")


if __name__ == "__main__":
    main()
