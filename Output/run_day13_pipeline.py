
import argparse
import json
import sys

from pathlib import Path
from copy import deepcopy

ROOT = Path(__file__).resolve().parents[1]

sys.path.insert(0, str(ROOT / "src"))

from inference_contract import validate_input, create_response

from run_inference import initialize_pipeline, run_inference

from graph_reasoning import build_adjacency

def replay_example(example, root):

    record = deepcopy(example["input"])

    valid, errors = validate_input(record)

    if not valid:

        return create_response(
            record=record,
            status="invalid_input",
            error=errors
        )

    pipeline = initialize_pipeline(root)

    remove_ids = set(
        example.get("graph_override", {})
        .get("remove_edge_ids", [])
    )

    if remove_ids:

        original_edges = deepcopy(
            pipeline["accepted_edges"]
        )

        available_ids = {
            edge["edge_id"]
            for edge in original_edges
        }

        assert remove_ids <= available_ids

        controlled_edges = [
            edge for edge in original_edges
            if edge["edge_id"] not in remove_ids
        ]

        controlled_adjacency, accepted, rejected = (
            build_adjacency(
                controlled_edges,
                card_index=pipeline["card_index"]
            )
        )

        assert not rejected

        assert len(accepted) == (
            len(original_edges) - len(remove_ids)
        )

        response = run_inference(
            record,
            controlled_adjacency,
            pipeline["card_index"],
            pipeline["entity_names"]
        )

        assert (
            pipeline["accepted_edges"]
            == original_edges
        )

        return response

    return run_inference(
        record,
        pipeline["adjacency"],
        pipeline["card_index"],
        pipeline["entity_names"]
    )


def main():

    parser = argparse.ArgumentParser(
        description="Replay Day 13 inference examples"
    )

    parser.add_argument(
        "--examples",
        type=Path,
        default=ROOT / "Output" / "examples.jsonl"
    )

    parser.add_argument(
        "--output",
        type=Path,
        default=ROOT / "Output" / "day13_replay_results.jsonl"
    )

    args = parser.parse_args()

    with args.examples.open("r", encoding="utf-8") as file:

        examples = [
            json.loads(line)
            for line in file
            if line.strip()
        ]

    if not examples:
        raise ValueError("No replay examples found")

    results = []

    for example in examples:

        actual = replay_example(example, ROOT)

        expected = example["expected_output"]

        exact_match = actual == expected

        result = {
            "record_id": example["record_id"],
            "scenario": example["scenario"],
            "expected_output": expected,
            "actual_output": actual,
            "exact_output_match": exact_match,
            "validation": "PASS" if exact_match else "FAIL"
        }

        results.append(result)

        print(
            example["record_id"],
            actual["status"],
            result["validation"],
            sep=" | "
        )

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

    passed = sum(
        result["exact_output_match"]
        for result in results
    )

    print("Examples replayed:", len(results))
    print("Exact output matches:", passed)
    print("Results saved:", args.output)

    if passed != len(results):
        raise SystemExit(1)

    print("Standalone replay: PASS")


if __name__ == "__main__":
    main()
