from pathlib import Path
import hashlib
import json
import pandas as pd

from graph_reasoning import (
    build_adjacency,
    two_hop_lookup
)

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "Output"


def sha256_file(path):
    return hashlib.sha256(
        path.read_bytes()
    ).hexdigest()


def main():

    config = json.loads(
        (OUTPUT / "day12_component_config.json")
        .read_text(encoding="utf-8")
    )

    for filename, expected_hash in (
        config["input_fingerprints"].items()
    ):

        actual_hash = sha256_file(
            OUTPUT / filename
        )

        if actual_hash != expected_hash:
            raise ValueError(
                f"Input fingerprint mismatch: {filename}"
            )

    component_hash = sha256_file(
        ROOT / "src" / "graph_reasoning.py"
    )

    if component_hash != config["component_sha256"]:
        raise ValueError("Component fingerprint mismatch")

    print("Input and component fingerprints: PASS")

    features = pd.read_csv(
        OUTPUT / "pair_features.csv"
    )

    types = features[
        [
            "pair_id",
            "subject_id",
            "subject_type",
            "object_id",
            "object_type"
        ]
    ].copy()

    with open(
        OUTPUT / "cards.jsonl",
        encoding="utf-8"
    ) as file:

        cards = [
            json.loads(line)
            for line in file
            if line.strip()
        ]

    all_paths = []

    model_files = {
        "linear_baseline": "baseline_edges.csv",
        "neural_mlp": "neural_edges.csv"
    }

    for model, filename in model_files.items():

        edges = pd.read_csv(
            OUTPUT / filename
        )

        if not edges["split"].eq("dev").all():
            raise ValueError(
                "Only development edges are allowed"
            )

        families = set(edges["family_id"])

        dev_cards = [
            card for card in cards
            if card["family_id"] in families
        ]

        card_index = {
            card["sentence_id"]: card
            for card in dev_cards
        }

        assert len(card_index) == len(dev_cards)

        typed_edges = edges.merge(
            types,
            on=[
                "pair_id",
                "subject_id",
                "object_id"
            ],
            how="left",
            validate="one_to_one"
        )

        adjacency, accepted, rejected = (
            build_adjacency(
                typed_edges.to_dict("records"),
                card_index=card_index
            )
        )

        spacecraft_ids = sorted({
            subject
            for subject, relation in adjacency
            if relation == "carries"
        })

        for spacecraft in spacecraft_ids:

            result = two_hop_lookup(
                adjacency,
                spacecraft
            )

            for path in result["paths"]:

                all_paths.append({
                    "model": model,
                    **path,
                    "source_1_passage":
                        card_index[
                            path["sentence_1_id"]
                        ]["sentence"],
                    "source_2_passage":
                        card_index[
                            path["sentence_2_id"]
                        ]["sentence"],
                    "status": "supported_candidate"
                })

        print(
            f"{model}: "
            f"{len(accepted)} accepted, "
            f"{len(rejected)} rejected"
        )

    result_df = pd.DataFrame(all_paths)

    result_df.insert(
        0,
        "path_id",
        [
            f"PATH{i:03d}"
            for i in range(
                1, len(result_df) + 1
            )
        ]
    )

    result_df.to_csv(
        OUTPUT / "day12_rebuilt_component.csv",
        index=False
    )

    selected = result_df.loc[
        result_df["model"].eq(
            config["selected_model"]
        )
    ]

    selected.to_csv(
        OUTPUT / "day12_selected_component.csv",
        index=False
    )

    print("Total rebuilt paths:", len(result_df))
    print("Selected model paths:", len(selected))

    print("Standalone execution: PASS")


if __name__ == "__main__":
    main()
