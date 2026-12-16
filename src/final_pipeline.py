# P03 - Day 18 Final Candidate

from run_inference import initialize_pipeline, run_inference
from graph_reasoning import build_adjacency
from semantic_guard import apply_semantic_guard


def initialize_final_pipeline(root):

    original = initialize_pipeline(root)

    edges, semantic_rejections, audit = apply_semantic_guard(
        original["accepted_edges"],
        original["card_index"]
    )

    adjacency, accepted, structural_rejections = build_adjacency(
        edges,
        card_index=original["card_index"]
    )

    return {
        **original,
        "adjacency": adjacency,
        "accepted_edges": accepted,
        "rejected_edges": (
            original["rejected_edges"]
            + semantic_rejections
            + structural_rejections
        ),
        "semantic_audit": audit,
        "selected_setting": "B",
        "semantic_guard_enabled": True
    }


def run_final_inference(record, pipeline):

    return run_inference(
        record,
        pipeline["adjacency"],
        pipeline["card_index"],
        pipeline["entity_names"]
    )
