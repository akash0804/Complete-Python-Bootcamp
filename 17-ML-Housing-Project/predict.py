"""Load trained model and run a sample prediction."""

from __future__ import annotations

import argparse
from pathlib import Path

import joblib
import pandas as pd


FEATURES = [
    "MedInc",
    "HouseAge",
    "AveRooms",
    "AveBedrms",
    "Population",
    "AveOccup",
    "Latitude",
    "Longitude",
]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Predict housing value")
    parser.add_argument(
        "--model-path",
        default=Path(__file__).parent / "artifacts" / "housing_model.joblib",
        type=Path,
        help="Path to trained model artifact",
    )
    parser.add_argument(
        "--features",
        nargs=8,
        type=float,
        metavar=tuple(FEATURES),
        help="Provide 8 numeric feature values in dataset order",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    model = joblib.load(args.model_path)

    if args.features is None:
        # Example row: values are in the same order as FEATURES
        row = [8.3252, 41.0, 6.984127, 1.02381, 322.0, 2.555556, 37.88, -122.23]
    else:
        row = args.features

    input_df = pd.DataFrame([row], columns=FEATURES)
    prediction = float(model.predict(input_df)[0])

    print(f"Predicted median house value (in $100,000s): {prediction:.4f}")


if __name__ == "__main__":
    main()
