# ML Housing Price Project

A simple end-to-end machine learning project that trains a regression model for housing prices using a local housing dataset (`data/housing.csv`).

## What this project includes
- `data/housing.csv`: local housing dataset (no external download required).
- `train.py`: loads data, trains a model pipeline, evaluates metrics, and saves artifacts.
- `predict.py`: loads the saved model and generates a sample or custom prediction.
- `artifacts/metrics.json`: model metadata + evaluation metrics (generated after training).
- `artifacts/housing_model.joblib`: trained model pipeline (generated after training).

## Setup
From the repository root:

```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Train the model
```bash
python 17-ML-Housing-Project/train.py
```

Expected output:
- MAE, RMSE, and R² on the test split
- artifact files saved under `17-ML-Housing-Project/artifacts/`

## Run inference
Use the default sample row:

```bash
python 17-ML-Housing-Project/predict.py
```

Or provide your own feature values (8 numbers):

```bash
python 17-ML-Housing-Project/predict.py --features 8.3252 41 6.984 1.024 322 2.556 37.88 -122.23
```

> Prediction target is the median house value in units of **$100,000s**.
