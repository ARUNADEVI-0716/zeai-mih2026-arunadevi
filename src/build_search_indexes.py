import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd
import joblib

from scipy.sparse import save_npz
from sklearn.feature_extraction.text import TfidfVectorizer
from sentence_transformers import SentenceTransformer


MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

FAMILY_SPLIT = {
    "F01": "dev",
    "F02": "train",
    "F03": "train",
    "F04": "train",
    "F05": "sealed"
}


def build_indexes(cards_path, output_dir):

    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    with open(cards_path, encoding="utf-8") as f:
        cards = [
            json.loads(line)
            for line in f
            if line.strip()
        ]

    corpus = pd.DataFrame([
        {
            "evidence_id": card["sentence_id"],
            "card_id": card["card_id"],
            "family_id": card["family_id"],
            "source_url": card["source_url"],
            "text": card["sentence"],
            "split": FAMILY_SPLIT[card["family_id"]]
        }
        for card in cards
    ])

    corpus = corpus.sort_values(
        "evidence_id"
    ).reset_index(drop=True)

    assert corpus["evidence_id"].is_unique
    assert not corpus.isna().any().any()
    assert corpus["text"].str.strip().ne("").all()

    train = corpus[corpus["split"] == "train"]

    vectorizer = TfidfVectorizer(
        lowercase=True,
        ngram_range=(1, 2),
        sublinear_tf=True,
        norm="l2"
    )

    vectorizer.fit(train["text"])

    lexical = vectorizer.transform(corpus["text"])

    model = SentenceTransformer(
        MODEL_NAME,
        device="cpu"
    )

    dense = model.encode(
        corpus["text"].tolist(),
        batch_size=16,
        normalize_embeddings=True,
        convert_to_numpy=True,
        show_progress_bar=False
    )

    assert lexical.shape[0] == len(corpus)
    assert dense.shape[0] == len(corpus)
    assert np.isfinite(lexical.data).all()
    assert np.isfinite(dense).all()

    manifest = corpus[
        [
            "evidence_id",
            "card_id",
            "family_id",
            "source_url",
            "split"
        ]
    ].copy()

    manifest.insert(0, "row_index", range(len(manifest)))

    joblib.dump(
        vectorizer,
        output_dir / "lexical_vectorizer.joblib"
    )

    save_npz(
        output_dir / "lexical_matrix.npz",
        lexical
    )

    np.save(
        output_dir / "dense_embeddings.npy",
        dense,
        allow_pickle=False
    )

    corpus.to_csv(
        output_dir / "fact_sentences.csv",
        index=False
    )

    for name in ["lexical", "dense"]:
        manifest.to_csv(
            output_dir / f"{name}_source_manifest.csv",
            index=False
        )

    print("Training sentences:", len(train))
    print("Indexed sentences:", len(corpus))
    print("Lexical shape:", lexical.shape)
    print("Dense shape:", dense.shape)
    print("Index rebuild: PASS")


if __name__ == "__main__":

    parser = argparse.ArgumentParser()

    parser.add_argument("--cards", required=True)
    parser.add_argument("--output", required=True)

    args = parser.parse_args()

    build_indexes(args.cards, args.output)
