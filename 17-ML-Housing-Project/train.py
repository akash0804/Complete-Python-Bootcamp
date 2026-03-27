"""Train a housing price model using a local housing dataset."""

from __future__ import annotations

import json
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler


RANDOM_STATE = 42
TEST_SIZE = 0.2
TARGET_COLUMN = "MedHouseVal"


def rmse(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    """Compute root mean squared error."""
    return float(np.sqrt(mean_squared_error(y_true, y_pred)))


def train_and_evaluate(dataset_path: Path, output_dir: Path) -> dict[str, float]:
    """Train model and save artifacts."""
    data = pd.read_csv(dataset_path)

    X = data.drop(columns=[TARGET_COLUMN])
    y = data[TARGET_COLUMN]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=TEST_SIZE,
        random_state=RANDOM_STATE,
    )

    pipeline = Pipeline(
        steps=[
            ("scaler", StandardScaler()),
            (
                "model",
                RandomForestRegressor(
                    n_estimators=300,
                    max_depth=18,
                    random_state=RANDOM_STATE,
                    n_jobs=-1,
                ),
            ),
        ]
    )

    pipeline.fit(X_train, y_train)
    predictions = pipeline.predict(X_test)

    metrics = {
        "mae": float(mean_absolute_error(y_test, predictions)),
        "rmse": rmse(y_test.to_numpy(), predictions),
        "r2": float(r2_score(y_test, predictions)),
    }

    output_dir.mkdir(parents=True, exist_ok=True)
    joblib.dump(pipeline, output_dir / "housing_model.joblib")

    metadata = {
        "dataset": str(dataset_path),
        "feature_names": X.columns.tolist(),
        "target_name": TARGET_COLUMN,
        "random_state": RANDOM_STATE,
        "test_size": TEST_SIZE,
        "metrics": metrics,
    }

    with (output_dir / "metrics.json").open("w", encoding="utf-8") as f:
        json.dump(metadata, f, indent=2)

    return metrics


if __name__ == "__main__":
    root = Path(__file__).parent
    artifact_path = root / "artifacts"
    dataset = root / "data" / "housing.csv"

    scores = train_and_evaluate(dataset, artifact_path)

    print("Training complete. Evaluation metrics:")
    print(f"MAE : {scores['mae']:.4f}")
    print(f"RMSE: {scores['rmse']:.4f}")
    print(f"R2  : {scores['r2']:.4f}")
    print(f"Artifacts written to: {artifact_path}")
