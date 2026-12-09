# P03 - Space Mission Knowledge Graph
# Day 13 Task 1 - Inference Contract

REQUIRED_INPUT_FIELDS = ['observable_ids', 'question', 'record_id', 'spacecraft_id']
REQUIRED_OUTPUT_FIELDS = ['answer', 'error', 'evidence_ids', 'paths', 'question', 'record_id', 'status']

REQUIRED_INPUT_FIELDS = set(REQUIRED_INPUT_FIELDS)
REQUIRED_OUTPUT_FIELDS = set(REQUIRED_OUTPUT_FIELDS)

def validate_input(record):

    if not isinstance(record, dict):
        return False, ["Input must be a dictionary"]

    errors = []

    missing = sorted(
        REQUIRED_INPUT_FIELDS - record.keys()
    )

    for field in missing:
        errors.append(f"Missing required field: {field}")

    for field in [
        "record_id",
        "question",
        "spacecraft_id"
    ]:
        if field in record:
            value = record[field]

            if not isinstance(value, str) or not value.strip():
                errors.append(f"Invalid field: {field}")

    if "observable_ids" in record:

        values = record["observable_ids"]

        if (
            not isinstance(values, list)
            or not values
            or not all(
                isinstance(v, str) and v.strip()
                for v in values
            )
        ):
            errors.append("Invalid field: observable_ids")

    if record.get("instrument_id") is not None:

        value = record["instrument_id"]

        if not isinstance(value, str) or not value.strip():
            errors.append("Invalid field: instrument_id")

    return len(errors) == 0, errors


def create_response(
    record,
    status,
    answer=None,
    paths=None,
    evidence_ids=None,
    error=None
):

    record = record if isinstance(record, dict) else {}

    return {
        "record_id": record.get("record_id"),
        "question": record.get("question"),
        "status": status,
        "answer": answer,
        "paths": paths if paths is not None else [],
        "evidence_ids": (
            evidence_ids if evidence_ids is not None else []
        ),
        "error": error
    }
