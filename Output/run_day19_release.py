# P03 - Day 19 Standalone Release Demonstration

import argparse
import json
import sys
from copy import deepcopy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from final_pipeline import (
    initialize_final_pipeline,
    run_final_inference
)
from stress_transform import remove_second_edges
from graph_reasoning import build_adjacency


def run_release(input_path):

    sample = json.loads(
        Path(input_path).read_text(encoding="utf-8")
    )

    candidate = json.loads(
        (ROOT / "Output/day18_final_candidate.json")
        .read_text(encoding="utf-8")
    )

    assert sample["candidate_id"] == candidate["candidate_id"]

    pipeline = initialize_final_pipeline(ROOT)

    assert pipeline["selected_setting"] == "B"
    assert pipeline["semantic_guard_enabled"] is True

    results = []

    for scenario in sample["scenarios"]:

        active_pipeline = deepcopy(pipeline)

        removed_ids = scenario.get("remove_edge_ids", [])

        if removed_ids:

            edges = remove_second_edges(
                active_pipeline["accepted_edges"],
                removed_ids
            )

            adjacency, accepted, rejected = build_adjacency(
                edges,
                card_index=active_pipeline["card_index"]
            )

            active_pipeline["adjacency"] = adjacency
            active_pipeline["accepted_edges"] = accepted

        result = run_final_inference(
            scenario["input"],
            active_pipeline
        )

        results.append({
            "scenario": scenario["scenario"],
            "output": result
        })

    return {
        "candidate_id": sample["candidate_id"],
        "results": results
    }


def main():

    parser = argparse.ArgumentParser(
        description="ASTRA-KG frozen candidate demonstration"
    )

    parser.add_argument(
        "--input",
        type=Path,
        default=ROOT / "Output/day19_sample_input.json"
    )

    parser.add_argument(
        "--output",
        type=Path,
        required=True
    )

    args = parser.parse_args()

    result = run_release(args.input)

    args.output.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    args.output.write_text(
        json.dumps(result, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )

    for item in result["results"]:

        print("Scenario:", item["scenario"])
        print("Status:", item["output"]["status"])
        print("Answer:", item["output"]["answer"])
        print()

    print("Saved:", args.output)


if __name__ == "__main__":
    main()
