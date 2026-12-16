# P03 - Day 18 Semantic Relation Guard

import re
import unicodedata


def normalize_text(text):
    text = unicodedata.normalize("NFKC", str(text))
    return " ".join(text.casefold().split())


def contains_entity(text, entity_name):
    name = normalize_text(entity_name)

    if not name:
        return False

    pattern = r"(?<!\w)" + re.escape(name) + r"(?!\w)"

    return bool(
        re.search(pattern, normalize_text(text))
    )


def validate_semantic_relation(edge, card_index):

    if edge["relation"] != "measures":
        return True, "relation_not_targeted"

    card = card_index.get(edge["sentence_id"])

    if card is None:
        return False, "missing_source_card"

    names = {
        entity["entity_id"]: entity["name"]
        for entity in card["entities"]
    }

    subject = names.get(edge["subject_id"])
    obj = names.get(edge["object_id"])

    if not subject or not obj:
        return True, "entity_name_unresolved"

    clauses = [
        clause.strip()
        for clause in card["sentence"].split(";")
        if clause.strip()
    ]

    if len(clauses) <= 1:
        return True, "no_explicit_clause_boundary"

    subject_clauses = {
        i for i, clause in enumerate(clauses)
        if contains_entity(clause, subject)
    }

    object_clauses = {
        i for i, clause in enumerate(clauses)
        if contains_entity(clause, obj)
    }

    if not subject_clauses or not object_clauses:
        return True, "entity_mention_unresolved"

    if subject_clauses & object_clauses:
        return True, "shared_clause"

    return False, "cross_clause_semantic_mismatch"


def apply_semantic_guard(edges, card_index):

    accepted = []
    rejected = []
    audit = []

    for original in edges:

        edge = dict(original)

        valid, reason = validate_semantic_relation(
            edge, card_index
        )

        audit.append({
            "edge_id": edge["edge_id"],
            "pair_id": edge["pair_id"],
            "relation": edge["relation"],
            "accepted": valid,
            "reason": reason
        })

        if valid:
            accepted.append(edge)
        else:
            rejected.append({
                **edge,
                "rejection_reason": reason
            })

    return accepted, rejected, audit
