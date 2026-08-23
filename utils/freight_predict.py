"""
Freight Cost Prediction utilities.

Loads the trained Linear Regression model from the freight_cost_prediction
pipeline without retraining. Feature engineering matches prepare_features():
X = Dollars, y = Freight.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

import joblib
import pandas as pd

# ---------------------------------------------------------------------------
# Paths — reuse existing trained artifact exactly as saved during training
# ---------------------------------------------------------------------------
PROJECT_ROOT = Path(__file__).resolve().parent.parent
MODEL_PATH = PROJECT_ROOT / "models" / "predict_freight_model.pkl"

# Feature order must match training (feature_names_in_ == ['Dollars'])
FEATURE_COLUMNS = ["Dollars"]

FEATURE_LABELS = {
    "Dollars": "Invoice Amount (USD)",
}

FEATURE_HELP = {
    "Dollars": "Total dollar amount on the vendor invoice",
}

CURRENCY = "USD"

_model = None


def get_feature_schema() -> list[dict[str, str]]:
    """Return form field metadata for the freight prediction UI."""
    return [
        {
            "name": name,
            "label": FEATURE_LABELS[name],
            "help": FEATURE_HELP[name],
            "step": "any",
        }
        for name in FEATURE_COLUMNS
    ]


def load_model(model_path: Path | str = MODEL_PATH):
    """Load (and cache) the trained freight cost regressor."""
    global _model
    if _model is None:
        path = Path(model_path)
        if not path.exists():
            raise FileNotFoundError(f"Freight model not found: {path}")
        _model = joblib.load(path)
    return _model


def _validate_and_build_frame(input_data: dict[str, Any]) -> pd.DataFrame:
    """Validate required features and build a single-row DataFrame."""
    missing = [col for col in FEATURE_COLUMNS if col not in input_data]
    if missing:
        raise ValueError(f"Missing required features: {', '.join(missing)}")

    row = {}
    for col in FEATURE_COLUMNS:
        try:
            value = float(input_data[col])
        except (TypeError, ValueError) as exc:
            raise ValueError(f"Invalid numeric value for '{col}'") from exc
        if value < 0:
            raise ValueError("Invoice amount (Dollars) cannot be negative")
        row[col] = value

    return pd.DataFrame([row], columns=FEATURE_COLUMNS)


def predict_freight_cost(input_data: dict[str, Any]) -> dict[str, Any]:
    """
    Predict estimated freight cost from invoice dollar amount.

    Args:
        input_data: Mapping containing the 'Dollars' feature.

    Returns:
        Dictionary with estimated freight cost, currency, and formatting.
    """
    model = load_model()
    input_df = _validate_and_build_frame(input_data)

    prediction = float(model.predict(input_df)[0])
    # Freight cost should not be negative for display purposes
    prediction = max(prediction, 0.0)

    return {
        "success": True,
        "module": "freight",
        "freight_cost": round(prediction, 2),
        "freight_cost_formatted": f"${prediction:,.2f}",
        "currency": CURRENCY,
        "inputs": input_df.iloc[0].to_dict(),
        "message": "Freight cost estimated successfully from invoice amount.",
    }
