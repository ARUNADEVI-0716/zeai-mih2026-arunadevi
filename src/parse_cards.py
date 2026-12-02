
import json
import csv
import argparse
from pathlib import Path

def parse(input_path, output_dir):

    output_dir.mkdir(parents=True, exist_ok=True)

    accepted = []
    rejected = []
    duplicates = []
    pairs = []
    seen = {}

    with input_path.open(encoding="utf-8") as f:
        records = [json.loads(line) for line in f if line.strip()]

    for record in records:

        cid = record.get("card_id", "")

        required = [
            "card_id", "sentence_id", "family_id",
            "source_url", "sentence", "entities",
            "candidate_pairs"
        ]

        missing = [k for k in required if not record.get(k)]

        if missing:
            rejected.append({
                "record_id": cid,
                "reason": "Missing fields: " + ", ".join(missing)
            })
            continue

        if cid in seen:
            if record == seen[cid]:
                duplicates.append(cid)
            else:
                rejected.append({
                    "record_id": cid,
                    "reason": "Conflicting duplicate ID"
                })
            continue

        seen[cid] = record
        normalized = record.copy()

        normalized["candidate_pairs"] = [
            {k: v for k, v in p.items() if k != "relation"}
            for p in record["candidate_pairs"]
        ]

        accepted.append(normalized)
        pairs.extend(record["candidate_pairs"])

    with (output_dir / "cards.jsonl").open(
        "w", encoding="utf-8"
    ) as f:
        for card in accepted:
            f.write(json.dumps(card, ensure_ascii=False) + "\n")

    def write_csv(name, rows, fields):
        with (output_dir / name).open(
            "w", newline="", encoding="utf-8"
        ) as f:
            writer = csv.DictWriter(f, fieldnames=fields)
            writer.writeheader()
            writer.writerows(rows)

    write_csv("candidate_pairs.csv", pairs, [
        "pair_id", "subject_id", "object_id",
        "sentence_id", "family_id", "relation"
    ])

    write_csv("rejects.csv", rejected, [
        "record_id", "reason"
    ])

    summary = {
        "raw_records": len(records),
        "accepted_records": len(accepted),
        "rejected_records": len(rejected),
        "duplicate_records": len(duplicates),
        "candidate_pairs": len(pairs)
    }

    assert len(records) == (
        len(accepted) + len(rejected) + len(duplicates)
    )

    write_csv("reconciliation.csv", [summary], list(summary))

    print(summary)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    parse(Path(args.input), Path(args.output))
