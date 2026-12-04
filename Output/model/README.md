# Baseline Model Reload

Use the existing Python 3.11 environment.

From the Day_10 directory:

python Output/model/load_baseline.py --features Output/model/replay_features.csv --model-dir Output/model --output Output/replay_cli_predictions.csv

The command loads saved weights and fitted
preprocessing without training the model again.

Compare the resulting pair IDs and predictions
with Output/reload_checks.csv.

Do not use sealed test features or labels.
