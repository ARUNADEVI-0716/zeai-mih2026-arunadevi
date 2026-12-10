# P03 - Space Mission Knowledge Graph
# Day 13 Task 2 - Integrated Inference Pipeline

import sys
import json
import hashlib
from pathlib import Path

import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[1]

sys.path.insert(0, str(ROOT / "Output" / "model"))

from load_baseline import load_baseline, score
from inference_contract import validate_input, create_response
from graph_reasoning import build_adjacency, two_hop_lookup
from evidence_guard import (
    validate_path_evidence,
    create_failure_log
)


def initialize_pipeline(root):

    root = Path(root)

    output = root / "Output"
    model_dir = output / "model"

    config = json.loads(
        (output / "day12_component_config.json")
        .read_text(encoding="utf-8")
    )

    assert config["selected_model"] == "linear_baseline"

    for filename, expected_hash in config[
        "input_fingerprints"
    ].items():

        actual_hash = hashlib.sha256(
            (output / filename).read_bytes()
        ).hexdigest()

        assert actual_hash == expected_hash, filename

    assert hashlib.sha256(
        (root / "src" / "graph_reasoning.py").read_bytes()
    ).hexdigest() == config["component_sha256"]

    features = pd.read_csv(
        output / "pair_features.csv"
    )

    dev = pd.read_csv(
        output / "model_dev.csv"
    )

    saved_edges = pd.read_csv(
        output / "baseline_edges.csv"
    )

    assert dev["split"].eq("dev").all()
    assert dev["pair_id"].is_unique
    assert features["pair_id"].is_unique

    selected_features = (
        features.set_index("pair_id")
        .loc[dev["pair_id"].tolist()]
        .reset_index()
    )

    assert set(selected_features["family_id"]) == {"F01"}

    _, _, spec = load_baseline(model_dir)

    required_columns = sorted(set(
        spec["categorical_features"]
        + spec["numeric_features"]
        + spec["binary_features"]
        + [spec["text_feature"]]
    ))

    labels, probabilities = score(
        selected_features[required_columns],
        model_dir
    )

    predictions = pd.DataFrame({
        "pair_id": selected_features["pair_id"],
        "relation": labels,
        "confidence": probabilities.max(axis=1)
    })

    predictions = predictions.loc[
        predictions["relation"].ne("unrelated")
    ].copy()

    sentence_ids = set(
        selected_features["sentence_id"]
    )

    cards = []

    with (output / "cards.jsonl").open(
        encoding="utf-8"
    ) as file:

        for line in file:

            if not line.strip():
                continue

            card = json.loads(line)

            if (
                card["family_id"] == "F01"
                and card["sentence_id"] in sentence_ids
            ):
                cards.append(card)

    card_index = {
        card["sentence_id"]: card
        for card in cards
    }

    assert sentence_ids <= set(card_index)

    metadata = selected_features[[
        "pair_id",
        "subject_id",
        "object_id",
        "subject_type",
        "object_type",
        "sentence_id",
        "family_id"
    ]]

    edges = predictions.merge(
        metadata,
        on="pair_id",
        validate="one_to_one"
    )

    edge_ids = saved_edges.set_index(
        "pair_id"
    )["edge_id"].to_dict()

    edges["edge_id"] = edges["pair_id"].map(
        lambda pid: edge_ids.get(pid, f"D13_{pid}")
    )

    edges["source_url"] = edges["sentence_id"].map(
        lambda sid: card_index[sid]["source_url"]
    )

    edges["split"] = "dev"
    edges["run_id"] = "P03_D13_integrated_v1"
    edges["graph_version"] = "integrated_v1"

    edges = edges.sort_values(
        "edge_id"
    ).reset_index(drop=True)

    adjacency, accepted, rejected = build_adjacency(
        edges.to_dict("records"),
        card_index=card_index
    )

    entity_names = {}

    for card in cards:

        for entity in card["entities"]:

            entity_names.setdefault(
                entity["entity_id"],
                entity["name"]
            )

    return {
        "adjacency": adjacency,
        "card_index": card_index,
        "entity_names": entity_names,
        "accepted_edges": accepted,
        "rejected_edges": rejected,
        "candidate_count": len(selected_features),
        "predicted_edge_count": len(edges)
    }


def run_inference(
    record,
    adjacency,
    card_index,
    entity_names
):

    valid, errors = validate_input(record)

    if not valid:

        return create_response(
            record=record,
            status="invalid_input",
            error=errors
        )

    all_paths = []
    missing_observables = []

    for observable_id in record["observable_ids"]:

        result = two_hop_lookup(
            adjacency,
            spacecraft_id=record["spacecraft_id"],
            instrument_id=record.get("instrument_id"),
            observable_id=observable_id
        )

        if (
            result["status"] != "supported_candidate"
            or not result["paths"]
        ):

            missing_observables.append(observable_id)
            continue

        supported_paths = []
        evidence_errors = []

        for path in result["paths"]:

            valid_evidence, errors = validate_path_evidence(
                path, card_index
            )

            if valid_evidence:
                supported_paths.append(path)
            else:
                evidence_errors.extend(errors)

        if not supported_paths:

            failure = create_failure_log(
                record,
                "missing_source_evidence",
                evidence_errors
            )

            return create_response(
                record=record,
                status="insufficient_evidence",
                answer="Insufficient evidence",
                error=failure["failure_reason"] + ": " +
                      "; ".join(failure["details"])
            )

        for path in supported_paths:

            enriched_path = dict(path)

            enriched_path["evidence"] = []

            for hop in [1, 2]:

                sentence_id = path[f"sentence_{hop}_id"]

                card = card_index[sentence_id]

                enriched_path["evidence"].append({
                    "hop": hop,
                    "edge_id": path[f"edge_{hop}_id"],
                    "pair_id": path[f"pair_{hop}_id"],
                    "sentence_id": sentence_id,
                    "card_id": card["card_id"],
                    "passage": card["sentence"],
                    "source_url": card["source_url"]
                })

            all_paths.append(enriched_path)

    if missing_observables:

        return create_response(
            record=record,
            status="insufficient_evidence",
            answer="Insufficient evidence",
            error={
                "message": "Required graph edge is unavailable",
                "missing_observable_ids": missing_observables
            }["message"] + ": " + ", ".join(missing_observables)
        )

    evidence_ids = list(dict.fromkeys(
        evidence["sentence_id"]
        for path in all_paths
        for evidence in path["evidence"]
    ))

    if record.get("instrument_id"):

        answer_ids = [
            path["observable_id"]
            for path in all_paths
        ]

    else:

        answer_ids = [
            path["instrument_id"]
            for path in all_paths
        ]

    answer_names = list(dict.fromkeys(
        entity_names.get(entity_id, entity_id)
        for entity_id in answer_ids
    ))

    return create_response(
        record=record,
        status="supported_candidate",
        answer=", ".join(answer_names),
        paths=all_paths,
        evidence_ids=evidence_ids
    )


def main():

    import argparse

    parser = argparse.ArgumentParser(
        description="P03 Space Mission Knowledge Graph"
    )

    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)

    args = parser.parse_args()

    root = Path(__file__).resolve().parents[1]

    record = json.loads(
        Path(args.input).read_text(encoding="utf-8")
    )

    valid, errors = validate_input(record)

    if not valid:

        response = create_response(
            record=record,
            status="invalid_input",
            error=errors
        )

    else:

        pipeline = initialize_pipeline(root)

        response = run_inference(
            record,
            pipeline["adjacency"],
            pipeline["card_index"],
            pipeline["entity_names"]
        )

    destination = Path(args.output)

    destination.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    destination.write_text(
        json.dumps(
            response,
            indent=2,
            ensure_ascii=False
        ),
        encoding="utf-8"
    )

    print("Record ID:", response["record_id"])
    print("Status:", response["status"])
    print("Answer:", response["answer"])
    print("Evidence IDs:", response["evidence_ids"])
    print("Saved:", destination)


if __name__ == "__main__":
    main()
