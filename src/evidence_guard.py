# P03 - Space Mission Knowledge Graph
# Day 14 Task 2 - Evidence Guard

def validate_path_evidence(path, card_index):

    errors = []

    for hop in (1, 2):

        sentence_id = path.get(f"sentence_{hop}_id")
        edge_id = path.get(f"edge_{hop}_id")
        pair_id = path.get(f"pair_{hop}_id")

        if not sentence_id or not edge_id or not pair_id:
            errors.append(
                f"Hop {hop}: incomplete graph evidence reference"
            )
            continue

        card = card_index.get(sentence_id)

        if card is None:
            errors.append(
                f"Hop {hop}: missing source card {sentence_id}"
            )
            continue

        for field in ("card_id", "sentence", "source_url"):

            value = card.get(field)

            if not isinstance(value, str) or not value.strip():
                errors.append(
                    f"Hop {hop}: missing {field} in {sentence_id}"
                )

    return len(errors) == 0, errors


def create_failure_log(record, reason, details=None):

    return {
        "record_id": record.get("record_id"),
        "status": "insufficient_evidence",
        "failure_reason": reason,
        "details": details if details is not None else []
    }
