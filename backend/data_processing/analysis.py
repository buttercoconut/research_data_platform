"""Data analysis utilities.

Placeholder functions for statistical analysis, ML model training, etc.
"""

from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error

# Simple statistical summary

def compute_summary(df: pd.DataFrame) -> dict:
    return {
        "mean": df.mean().to_dict(),
        "median": df.median().to_dict(),
        "std": df.std().to_dict(),
    }

# Linear regression example

def train_linear_regression(df: pd.DataFrame, target_col: str, feature_cols: list[str]) -> dict:
    X = df[feature_cols].values
    y = df[target_col].values
    model = LinearRegression()
    model.fit(X, y)
    predictions = model.predict(X)
    mse = mean_squared_error(y, predictions)
    return {
        "coefficients": model.coef_.tolist(),
        "intercept": model.intercept_,
        "mse": mse,
    }

__all__ = ["compute_summary", "train_linear_regression"]
