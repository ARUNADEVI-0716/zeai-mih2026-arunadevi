import argparse
import json
import re
from pathlib import Path
from itertools import product

import pandas as pd

def find_mentions(sentence, mention):
    pattern = (
        r"(?<!\w)" +
        re.escape(mention) +
        r"(?!\w)"
    )

    return [
        {
            "original_text": match.group(),
            "normalized_text": match.group().casefold(),
            "start": match.start(),
            "end": match.end()
        }
        for match in re.finditer(
            pattern, sentence, flags=re.IGNORECASE
        )
    ]


def calculate_pair_features(sentence, subject, obj):

    s_start = int(subject["start"])
    s_end = int(subject["end"])

    o_start = int(obj["start"])
    o_end = int(obj["end"])

    if s_end <= o_start:
        order = "subject_before_object"
        between = sentence[s_end:o_start]

    elif o_end <= s_start:
        order = "object_before_subject"
        between = sentence[o_end:s_start]

    else:
        order = "overlapping"
        between = ""

    return {
        "subject_start": s_start,
        "subject_end": s_end,
        "object_start": o_start,
        "object_end": o_end,
        "subject_type": subject["entity_type"],
        "object_type": obj["entity_type"],
        "entity_order": order,
        "character_distance": len(between),
        "lexical_distance": len(re.findall(r"\b\w+\b", between)),
        "between_text": between.strip(),
        "subject_before_object": int(s_start < o_start)
    }


def select_mention_pair(subject_mentions, object_mentions):

    candidates = list(product(
        subject_mentions.to_dict("records"),
        object_mentions.to_dict("records")
    ))

    def ranking(pair):
        s, o = pair

        gap = max(
            0,
            o["start"] - s["end"],
            s["start"] - o["end"]
        )

        return (
            gap,
            s["start"],
            o["start"],
            s["end"],
            o["end"]
        )

    return min(candidates, key=ranking)




def build_dataset(cards_path, pairs_path, context_path, alias_path):

    with Path(cards_path).open(encoding="utf-8-sig") as f:
        cards = [
            json.loads(line)
            for line in f if line.strip()
        ]

    pairs = pd.read_csv(pairs_path)
    aliases = pd.read_csv(alias_path, dtype=str)

    if aliases["alias_version"].nunique() != 1:
        raise ValueError("Inconsistent alias dictionary version")

    contexts = pd.read_csv(context_path)

    context_map = {
        (r["card_id"], r["entity_id"]): r["surface_text"]
        for r in contexts.to_dict("records")
    }

    evidence_rows = []
    recovered_rows = []

    for card in cards:
        for entity in card["entities"]:

            matches = find_mentions(
                card["sentence"], entity["name"]
            )

            method = "exact"

            if not matches:
                surface = context_map.get(
                    (card["card_id"], entity["entity_id"])
                )

                if surface:
                    matches = find_mentions(
                        card["sentence"], surface
                    )
                    method = "manual_context"

            if not matches:
                raise ValueError(
                    f"Missing mention: {card['card_id']} "
                    f"{entity['entity_id']}"
                )

            for mention in matches:

                row = {
                    "card_id": card["card_id"],
                    "sentence_id": card["sentence_id"],
                    "family_id": card["family_id"],
                    "entity_id": entity["entity_id"],
                    "entity_type": entity["type"],
                    "source_url": card["source_url"],
                    **mention,
                    "offset_verified": (
                        card["sentence"][
                            mention["start"]:mention["end"]
                        ] == mention["original_text"]
                    ),
                    "match_method": method
                }

                if method == "exact":
                    evidence_rows.append(row)
                else:
                    recovered_rows.append(row)

    evidence = pd.DataFrame(
        evidence_rows + recovered_rows
    ).drop_duplicates(
        subset=["card_id", "entity_id", "start", "end"]
    )

    sentences = {
        card["sentence_id"]: card["sentence"]
        for card in cards
    }

    feature_rows = []

    for pair in pairs.to_dict("records"):

        sid = pair["sentence_id"]

        subset = evidence[
            evidence["sentence_id"] == sid
        ]

        subjects = subset[
            subset["entity_id"] == pair["subject_id"]
        ]

        objects = subset[
            subset["entity_id"] == pair["object_id"]
        ]

        if subjects.empty or objects.empty:
            raise ValueError(
                f"Missing pair evidence: {pair['pair_id']}"
            )

        subject, obj = select_mention_pair(
            subjects, objects
        )

        feature_rows.append({
            "pair_id": pair["pair_id"],
            "sentence_id": sid,
            "family_id": pair["family_id"],
            "subject_id": pair["subject_id"],
            "object_id": pair["object_id"],
            "subject_mention": subject["original_text"],
            "object_mention": obj["original_text"],
            "subject_match_method": subject["match_method"],
            "object_match_method": obj["match_method"],
            **calculate_pair_features(
                sentences[sid], subject, obj
            )
        })

    features = pd.DataFrame(feature_rows)

    assert len(features) == len(pairs)
    assert features["pair_id"].is_unique
    assert "relation" not in features.columns
    assert evidence["offset_verified"].all()

    return features, evidence


def main():

    parser = argparse.ArgumentParser(
        description="Rebuild space mission relation features"
    )

    parser.add_argument("--cards", required=True)
    parser.add_argument("--pairs", required=True)
    parser.add_argument("--context", required=True)
    parser.add_argument("--aliases", required=True)
    parser.add_argument("--output", required=True)

    args = parser.parse_args()

    features, evidence = build_dataset(
        args.cards,
        args.pairs,
        args.context,
        args.aliases
    )

    output = Path(args.output)
    output.mkdir(parents=True, exist_ok=True)

    features.to_csv(
        output / "pair_features.csv", index=False
    )

    evidence.to_csv(
        output / "evidence_map.csv", index=False
    )

    print("Generated feature rows:", len(features))
    print("Generated evidence spans:", len(evidence))
    print("Rebuild completed successfully.")


if __name__ == "__main__":
    main()
