"""Natural language adapter for the P03 inference pipeline."""

import re
import csv
from pathlib import Path
from uuid import uuid4


def normalize(text):
    return " ".join(
        re.findall(r"\w+", text.casefold())
    )


def build_alias_index(pipeline, root):
    aliases = {}

    def add_alias(entity_id, name):
        name = normalize(name)
        if name:
            aliases.setdefault(name, set()).add(entity_id)

    for entity_id, name in pipeline["entity_names"].items():
        add_alias(entity_id, name)

        short_name = entity_id.split("_", 1)[1]
        add_alias(entity_id, short_name.replace("_", " "))

    alias_file = Path(root) / "Output" / "alias_dictionary.csv"

    with alias_file.open(encoding="utf-8-sig") as file:
        for row in csv.DictReader(file):
            entity_id = row["entity_id"]

            if entity_id not in pipeline["entity_names"]:
                continue

            add_alias(entity_id, row["alias"])
            add_alias(entity_id, row["full_name"])

    extra_aliases = {
        "SC_VIKRAM": ["Vikram", "Vikram Lander"],
        "SC_PRAGYAN": ["Pragyan", "Pragyan Rover"],
        "OBS_LUNAR_TEMP": ["Lunar temperature"],
        "OBS_SEISMICITY": ["Seismic activity"],
        "INS_LP": ["Langmuir Probe"]
    }

    for entity_id, names in extra_aliases.items():
        if entity_id in pipeline["entity_names"]:
            for name in names:
                add_alias(entity_id, name)

    return aliases


def identify_entities(question, aliases):
    text = normalize(question)
    matches = set()
    occupied = []

    for alias in sorted(aliases, key=len, reverse=True):
        pattern = r"\b" + re.escape(alias) + r"\b"

        for match in re.finditer(pattern, text):
            start, end = match.span()

            if any(
                start < old_end and end > old_start
                for old_start, old_end in occupied
            ):
                continue

            matches.update(aliases[alias])
            occupied.append((start, end))

    return sorted(matches)


def parse_question(question, pipeline, root):
    if not isinstance(question, str) or not question.strip():
        raise ValueError("Please enter a question.")

    aliases = build_alias_index(pipeline, root)
    entities = identify_entities(question, aliases)

    spacecraft = [e for e in entities if e.startswith("SC_")]
    instruments = [e for e in entities if e.startswith("INS_")]
    observables = [e for e in entities if e.startswith("OBS_")]

    if len(spacecraft) != 1:
        raise ValueError(
            "Please specify one supported spacecraft: "
            "Vikram or Pragyan."
        )

    if len(instruments) > 1:
        raise ValueError("Please specify only one instrument.")

    text = normalize(question)

    edges = pipeline["accepted_edges"]

    record = {
        "record_id": "UI_" + uuid4().hex[:8],
        "question": question.strip(),
        "spacecraft_id": spacecraft[0]
    }

    # Instrument discovery question
    if re.match(r"^(which|what) (instrument|payload)\b", text):
        if instruments:
            raise ValueError("Please ask for an unknown instrument.")

        if not observables:
            raise ValueError(
                "Please specify a supported observable."
            )

    # Observable discovery question
    elif re.match(r"^what (does|do)\b", text):
        if len(instruments) != 1:
            raise ValueError("Please specify one instrument.")

        if not re.search(
            r"\b(measure|measures|investigate|study|detect)\b",
            text
        ):
            raise ValueError("Unsupported question pattern.")

        instrument = instruments[0]
        record["instrument_id"] = instrument

        # Discover predicted observables from the graph.
        if not observables:
            observables = sorted({
                edge["object_id"]
                for edge in edges
                if edge["subject_id"] == instrument
                and edge["relation"] == "measures"
            })

    else:
        raise ValueError(
            "Try 'What does [instrument] carried by "
            "[spacecraft] measure?' or 'Which instrument "
            "on [spacecraft] measures [observable]?'"
        )

    if not observables:
        raise ValueError("No candidate observables found.")

    record["observable_ids"] = observables

    return record
