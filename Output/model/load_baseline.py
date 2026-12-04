
import json
import re
from pathlib import Path

import numpy as np
import pandas as pd


def load_baseline(model_dir):

    model_dir = Path(model_dir)

    with np.load(
        model_dir / "baseline_weights.npz",
        allow_pickle=False
    ) as arrays:

        W = arrays["W"].copy()
        b = arrays["b"].copy()

    spec = json.loads(
        (
            model_dir / "preprocessing.json"
        ).read_text(encoding="utf-8")
    )

    return W, b, spec


def transform(data, spec):

    blocks = []

    for col in spec["categorical_features"]:
        for value in spec["categories"][col]:

            blocks.append(
                (data[col] == value)
                .to_numpy(dtype=float)
            )

    for col in spec["numeric_features"]:

        blocks.append(
            (
                (
                    data[col]
                    - spec["numeric_mean"][col]
                )
                / spec["numeric_std"][col]
            ).to_numpy(dtype=float)
        )

    for col in spec["binary_features"]:

        blocks.append(
            data[col].to_numpy(dtype=float)
        )

    token_sets = [
        set(
            re.findall(
                spec["tokenizer"],
                str(text).lower()
            )
        )
        for text in data[spec["text_feature"]]
    ]

    for word in spec["vocabulary"]:

        blocks.append(
            np.array(
                [
                    word in tokens
                    for tokens in token_sets
                ],
                dtype=float
            )
        )

    X = np.column_stack(blocks)

    assert X.shape[1] == len(
        spec["feature_order"]
    )

    return X


def score(data, model_dir):

    W, b, spec = load_baseline(model_dir)

    X = transform(data, spec)

    scores = np.matmul(X, W) + b

    shifted = scores - scores.max(
        axis=1,
        keepdims=True
    )

    probabilities = np.exp(shifted)

    probabilities /= probabilities.sum(
        axis=1,
        keepdims=True
    )

    labels = np.array(spec["classes"])[
        np.argmax(scores, axis=1)
    ]

    return labels, probabilities


if __name__ == "__main__":

    import argparse

    parser = argparse.ArgumentParser()

    parser.add_argument("--features", required=True)
    parser.add_argument("--model-dir", required=True)
    parser.add_argument("--output", required=True)

    args = parser.parse_args()

    data = pd.read_csv(args.features)

    labels, probabilities = score(
        data,
        args.model_dir
    )

    result = pd.DataFrame({
        "pair_id": data["pair_id"],
        "linear_prediction": labels,
        "confidence": probabilities.max(axis=1)
    })

    result.to_csv(args.output, index=False)

    print("Saved:", args.output)
