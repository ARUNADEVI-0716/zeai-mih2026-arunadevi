# P03 - Day 17 Missing Second Edge Transformation

from copy import deepcopy

def remove_second_edges(accepted_edges, removed_edge_ids):

    edges = deepcopy(accepted_edges)
    removed_ids = set(removed_edge_ids)

    edge_index = {
        edge["edge_id"]: edge
        for edge in edges
    }

    assert removed_ids <= set(edge_index)

    for edge_id in removed_ids:
        assert edge_index[edge_id]["relation"] == "measures"

    disturbed_edges = [
        edge for edge in edges
        if edge["edge_id"] not in removed_ids
    ]

    assert len(edges) - len(disturbed_edges) == len(removed_ids)

    return disturbed_edges
