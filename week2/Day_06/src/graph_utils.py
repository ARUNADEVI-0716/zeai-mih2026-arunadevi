"""Reusable graph functions for P03 Space Mission Knowledge Graph."""

def build_adjacency(edges):
    adjacency = {}

    for subject, relation, obj in edges:
        adjacency.setdefault(subject, []).append(
            (relation, obj)
        )

    return adjacency

def find_two_hop_path(mission, observable, adjacency):
    for relation1, instrument in adjacency.get(mission, []):

        if relation1 != "carries":
            continue

        for relation2, target in adjacency.get(instrument, []):

            if relation2 == "measures" and target == observable:
                return {
                    "mission": mission,
                    "instrument": instrument,
                    "observable": observable,
                    "path": [
                        (mission, relation1, instrument),
                        (instrument, relation2, observable)
                    ],
                    "status": "Supported"
                }

    return {
        "mission": mission,
        "observable": observable,
        "status": "Insufficient evidence"
    }


def check_directed_relation(subject, relation, obj, adjacency):
    return (relation, obj) in adjacency.get(subject, [])
