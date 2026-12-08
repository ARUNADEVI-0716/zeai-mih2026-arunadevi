from collections import defaultdict
import math


ALLOWED_RELATIONS = {
    "carries": ("spacecraft", "instrument"),
    "measures": ("instrument", "observable")
}


def validate_edge_type(edge):
    relation = edge["relation"]

    subject_type = str(
        edge["subject_type"]
    ).strip().lower()

    object_type = str(
        edge["object_type"]
    ).strip().lower()

    return ALLOWED_RELATIONS.get(relation) == (
        subject_type,
        object_type
    )


def build_adjacency(edges, card_index=None):
    adjacency = defaultdict(list)
    accepted = []
    rejected = []

    required_fields = [
        "edge_id",
        "pair_id",
        "subject_id",
        "object_id",
        "relation",
        "subject_type",
        "object_type",
        "sentence_id",
        "family_id",
        "source_url",
        "confidence"
    ]

    for original in edges:
        edge = dict(original)

        missing = [
            field for field in required_fields
            if field not in edge
            or edge[field] is None
            or str(edge[field]).strip().lower()
            in {"", "nan", "none", "<na>"}
        ]

        if missing:
            rejected.append({
                **edge,
                "rejection_reason":
                    "missing_fields:" + ",".join(missing)
            })
            continue

        if not validate_edge_type(edge):
            rejected.append({
                **edge,
                "rejection_reason": "invalid_relation_type"
            })
            continue

        try:
            confidence = float(edge["confidence"])
        except (ValueError, TypeError):
            confidence = float("nan")

        if not math.isfinite(confidence) or not (
            0 <= confidence <= 1
        ):
            rejected.append({
                **edge,
                "rejection_reason": "invalid_confidence"
            })
            continue

        if card_index is not None:
            if not verify_edge_evidence(edge, card_index):
                rejected.append({
                    **edge,
                    "rejection_reason": "source_record_mismatch"
                })
                continue

        key = (
            edge["subject_id"],
            edge["relation"]
        )

        adjacency[key].append(edge)
        accepted.append(edge)

    for key in adjacency:
        adjacency[key].sort(
            key=lambda edge: edge["edge_id"]
        )

    return dict(adjacency), accepted, rejected


def direct_lookup(
    adjacency,
    subject_id,
    relation,
    object_id=None
):
    edges = adjacency.get(
        (subject_id, relation),
        []
    )

    if object_id is not None:
        edges = [
            edge for edge in edges
            if edge["object_id"] == object_id
        ]

    return edges


def two_hop_lookup(
    adjacency,
    spacecraft_id,
    instrument_id=None,
    observable_id=None
):
    paths = []

    first_edges = direct_lookup(
        adjacency,
        spacecraft_id,
        "carries",
        instrument_id
    )

    for first in first_edges:

        second_edges = direct_lookup(
            adjacency,
            first["object_id"],
            "measures",
            observable_id
        )

        for second in second_edges:

            if first["family_id"] != second["family_id"]:
                continue

            paths.append({
                "spacecraft_id": spacecraft_id,
                "instrument_id": first["object_id"],
                "observable_id": second["object_id"],
                "family_id": first["family_id"],
                "edge_1_id": first["edge_id"],
                "edge_2_id": second["edge_id"],
                "pair_1_id": first["pair_id"],
                "pair_2_id": second["pair_id"],
                "sentence_1_id": first["sentence_id"],
                "sentence_2_id": second["sentence_id"],
                "source_1_url": first["source_url"],
                "source_2_url": second["source_url"],
                "confidence_1": float(first["confidence"]),
                "confidence_2": float(second["confidence"]),
                "path_confidence": min(
                    float(first["confidence"]),
                    float(second["confidence"])
                )
            })

    return {
        "status": (
            "supported_candidate"
            if paths
            else "insufficient_evidence"
        ),
        "paths": paths
    }

def verify_edge_evidence(edge, card_index):

    card = card_index.get(edge["sentence_id"])

    if card is None:
        return False

    if card["family_id"] != edge["family_id"]:
        return False

    if card["source_url"] != edge["source_url"]:
        return False

    if not card["sentence"].strip():
        return False

    entities = {
        entity["entity_id"]: entity["type"]
        for entity in card["entities"]
    }

    if entities.get(edge["subject_id"]) != edge["subject_type"]:
        return False

    if entities.get(edge["object_id"]) != edge["object_type"]:
        return False

    return any(
        pair["pair_id"] == edge["pair_id"]
        and pair["subject_id"] == edge["subject_id"]
        and pair["object_id"] == edge["object_id"]
        and pair["sentence_id"] == edge["sentence_id"]
        and pair["family_id"] == edge["family_id"]
        for pair in card["candidate_pairs"]
    )
