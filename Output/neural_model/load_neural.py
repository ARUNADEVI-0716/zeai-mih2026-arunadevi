import json
from pathlib import Path
import importlib.util

import numpy as np


def load_neural(model_dir):
    model_dir = Path(model_dir)

    with np.load(
        model_dir / "neural_weights.npz",
        allow_pickle=False
    ) as arrays:
        weights = {
            key: arrays[key].copy()
            for key in ["W1", "b1", "W2", "b2"]
        }

    preprocessing = json.loads(
        (model_dir / "preprocessing.json").read_text(
            encoding="utf-8"
        )
    )

    config = json.loads(
        (model_dir / "config.json").read_text(
            encoding="utf-8"
        )
    )

    assert weights["W1"].shape == (61, 16)
    assert weights["b1"].shape == (16,)
    assert weights["W2"].shape == (16, 3)
    assert weights["b2"].shape == (3,)

    assert preprocessing["classes"] == config["classes"]

    return weights, preprocessing, config


def transform(data, preprocessing, model_dir):
    model_dir = Path(model_dir)

    baseline_loader_path = (
        model_dir.parent / "model" / "load_baseline.py"
    )

    spec = importlib.util.spec_from_file_location(
        "baseline_loader",
        baseline_loader_path
    )

    baseline_loader = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(baseline_loader)

    return baseline_loader.transform(
        data,
        preprocessing
    )


def score(data, model_dir):
    weights, preprocessing, config = load_neural(
        model_dir
    )

    X = transform(
        data,
        preprocessing,
        model_dir
    )

    hidden = np.maximum(
        X @ weights["W1"] + weights["b1"],
        0
    )

    logits = (
        hidden @ weights["W2"] + weights["b2"]
    )

    logits = logits - logits.max(
        axis=1,
        keepdims=True
    )

    exp_logits = np.exp(logits)

    probabilities = exp_logits / exp_logits.sum(
        axis=1,
        keepdims=True
    )

    classes = np.array(config["classes"])

    predictions = classes[
        probabilities.argmax(axis=1)
    ]

    return predictions, probabilities
