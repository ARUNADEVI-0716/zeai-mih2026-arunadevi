# P03 - Day 18 Split-aware Final Evaluation

import sys
import json
from pathlib import Path

import pandas as pd

from graph_reasoning import build_adjacency
from semantic_guard import apply_semantic_guard


def evaluate_partition(root, pair_ids, family_id, split):

    root = Path(root)
    output = root / "Output"
    model_dir = output / "model"

    if str(model_dir) not in sys.path:
        sys.path.insert(0, str(model_dir))

    from load_baseline import load_baseline, score

    features = pd.read_csv(output / "pair_features.csv")

    assert features["pair_id"].is_unique
    assert len(pair_ids) == len(set(pair_ids))

    selected = (
        features.set_index("pair_id")
        .loc[list(pair_ids)]
        .reset_index()
    )

    assert set(selected["family_id"]) == {family_id}

    _, _, spec = load_baseline(model_dir)

    required_columns = sorted(set(
        spec["categorical_features"]
        + spec["numeric_features"]
        + spec["binary_features"]
        + [spec["text_feature"]]
    ))

    labels, probabilities = score(
        selected[required_columns],
        model_dir
    )

    predictions = pd.DataFrame({
        "pair_id": selected["pair_id"],
        "relation": labels,
        "confidence": probabilities.max(axis=1)
    })

    sentence_ids = set(selected["sentence_id"])

    cards = []

    with (output / "cards.jsonl").open(
        encoding="utf-8"
    ) as file:

        for line in file:

            if not line.strip():
                continue

            card = json.loads(line)

            if (
                card["family_id"] == family_id
                and card["sentence_id"] in sentence_ids
            ):
                cards.append(card)

    card_index = {
        card["sentence_id"]: card
        for card in cards
    }

    assert sentence_ids <= set(card_index)

    metadata = selected[[
        "pair_id",
        "subject_id",
        "object_id",
        "subject_type",
        "object_type",
        "sentence_id",
        "family_id"
    ]]

    edges = predictions.loc[
        predictions["relation"].ne("unrelated")
    ].merge(
        metadata,
        on="pair_id",
        validate="one_to_one"
    )

    edges["edge_id"] = edges["pair_id"].map(
        lambda pid: f"D18_{pid}"
    )

    edges["source_url"] = edges["sentence_id"].map(
        lambda sid: card_index[sid]["source_url"]
    )

    edges["split"] = split
    edges["run_id"] = "P03_D18_final"
    edges["graph_version"] = "final_v1"

    edges = edges.sort_values("edge_id")

    _, accepted, structural_rejections = build_adjacency(
        edges.to_dict("records"),
        card_index=card_index
    )

    filtered, semantic_rejections, audit = (
        apply_semantic_guard(accepted, card_index)
    )

    adjacency, final_edges, final_rejections = (
        build_adjacency(
            filtered,
            card_index=card_index
        )
    )

    relation_map = {
        edge["pair_id"]: edge["relation"]
        for edge in final_edges
    }

    predictions["final_prediction"] = (
        predictions["pair_id"]
        .map(relation_map)
        .fillna("unrelated")
    )

    entity_names = {}

    for card in cards:
        for entity in card["entities"]:
            entity_names.setdefault(
                entity["entity_id"],
                entity["name"]
            )

    return {
        "predictions": predictions,
        "adjacency": adjacency,
        "accepted_edges": final_edges,
        "rejected_edges": (
            structural_rejections
            + semantic_rejections
            + final_rejections
        ),
        "semantic_audit": audit,
        "card_index": card_index,
        "entity_names": entity_names,
        "candidate_count": len(selected)
    }
