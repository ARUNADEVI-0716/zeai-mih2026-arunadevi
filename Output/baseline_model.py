
import numpy as np


def softmax(scores):
    shifted = scores - scores.max(
        axis=1, keepdims=True
    )

    exp_scores = np.exp(shifted)

    return exp_scores / exp_scores.sum(
        axis=1, keepdims=True
    )


def predict_scores(X, W, b):
    return np.matmul(X, W) + b


def predict(X, W, b):
    scores = predict_scores(X, W, b)
    probabilities = softmax(scores)
    return np.argmax(scores, axis=1), probabilities


def train_linear(
    X,
    y,
    n_classes=3,
    learning_rate=0.05,
    epochs=1000,
    l2=0.001,
    seed=7
):
    rng = np.random.default_rng(seed)

    n_samples, n_features = X.shape

    W = rng.normal(
        0, 0.01,
        size=(n_features, n_classes)
    )

    b = np.zeros(n_classes)

    Y = np.eye(n_classes)[y]

    history = []

    for epoch in range(epochs):
        scores = predict_scores(X, W, b)
        probabilities = softmax(scores)

        loss = -np.mean(
            np.log(
                probabilities[
                    np.arange(n_samples), y
                ] + 1e-12
            )
        )

        loss += 0.5 * l2 * np.sum(W ** 2)

        history.append(float(loss))

        error = probabilities - Y

        dW = (
            np.matmul(X.T, error) / n_samples
            + l2 * W
        )

        db = error.mean(axis=0)

        W -= learning_rate * dW
        b -= learning_rate * db

    return W, b, np.array(history)
