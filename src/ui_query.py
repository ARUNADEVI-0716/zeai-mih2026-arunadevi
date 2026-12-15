"""Strict UI adapter. Does not alter the registered inference candidate."""
import re
from question_parser import normalize, build_alias_index, parse_question


def _exact_entity(alias, prefix, aliases):
    options = {eid for eid in aliases.get(normalize(alias), set())
               if eid.startswith(prefix)}
    if len(options) != 1:
        raise ValueError(f"Unknown or ambiguous {prefix.rstrip('_').lower()} name: {alias}")
    return next(iter(options))


def parse_ui_question(question, pipeline, root):
    """Accept two explicit question formats; don't silently drop unknown terms."""
    if not isinstance(question, str) or not question.strip() or len(question) > 500:
        raise ValueError("Enter a question of 1–500 characters.")
    normalized = normalize(question)
    aliases = build_alias_index(pipeline, root)
    # The existing parser expands the graph-derived observables; don't hardcode answers.
    forward = re.fullmatch(
        r"what (?:does|do) (.+?) (?:carried by|on|aboard) (.+?) (?:measure|investigate|study|detect)",
        normalized,
    )
    reverse = re.fullmatch(
        r"(?:which|what) (?:instrument|payload) (?:on|carried by|aboard) (.+?) (?:measures|measure|investigates|studies|detects) (.+)",
        normalized,
    )
    if forward:
        ins = _exact_entity(forward[1], "INS_", aliases)
        sc = _exact_entity(forward[2], "SC_", aliases)
        record = parse_question(question, pipeline, root)
        if record.get("instrument_id") != ins or record.get("spacecraft_id") != sc:
            raise ValueError("The question contains ambiguous entity mentions.")
    elif reverse:
        sc = _exact_entity(reverse[1], "SC_", aliases)
        obs = _exact_entity(reverse[2], "OBS_", aliases)
        record = parse_question(question, pipeline, root)
        if record.get("spacecraft_id") != sc or record.get("observable_ids") != [obs]:
            raise ValueError("The question contains ambiguous entity mentions.")
    else:
        raise ValueError("Use 'What does [instrument] carried by [spacecraft] measure?' or "
                         "'Which instrument on [spacecraft] measures [observable]?'")
    return record


def requires_review(response):
    """Mark the documented P104 error in either forward or reverse queries."""
    return any(
        path.get("pair_2_id") == "P104" or path.get("edge_2_id") == "BE014"
        for path in response.get("paths", [])
    )


def graph_payload(pipeline):
    names = dict(pipeline["entity_names"])
    names.update({key: value for key, value in {
        "SC_VIKRAM": "Vikram Lander", "SC_PRAGYAN": "Pragyan Rover"
    }.items() if key in names})
    keys = ("edge_id", "pair_id", "subject_id", "object_id", "relation")
    edges = [{k: str(edge.get(k, "")) for k in keys}
             for edge in pipeline["accepted_edges"]]
    return {
        "names": names,
        "edges": edges,
        "counts": {
            "entities": len(names),
            "accepted": len(edges),
            "rejected": len(pipeline["rejected_edges"]),
            "candidates": int(pipeline["candidate_count"]),
        }
    }
