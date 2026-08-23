"""
Invoice Manual Approval Prediction utilities.

Loads the trained Random Forest classifier and StandardScaler
from the invoice_flagging pipeline without retraining.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

import joblib
import pandas as pd

# ---------------------------------------------------------------------------
# Paths — reuse existing trained artifacts exactly as saved during training
# ---------------------------------------------------------------------------
PROJECT_ROOT = Path(__file__).resolve().parent.parent
MODEL_PATH = PROJECT_ROOT / "models" / "predict_flag_invoice.pkl"
SCALER_PATH = PROJECT_ROOT / "models" / "scaler.pkl"

# Feature order must match training (train.py + scaler.feature_names_in_)
FEATURE_COLUMNS = [
    "invoice_quantity",
    "invoice_dollars",
    "Freight",
    "total_item_quantity",
    "total_item_dollars",
]

# Human-readable labels for the UI form
FEATURE_LABELS = {
    "invoice_quantity": "Invoice Quantity",
    "invoice_dollars": "Invoice Amount (USD)",
    "Freight": "Freight Cost (USD)",
    "total_item_quantity": "Total Item Quantity (PO)",
    "total_item_dollars": "Total Item Amount (USD)",
}

FEATURE_HELP = {
    "invoice_quantity": "Quantity listed on the vendor invoice",
    "invoice_dollars": "Dollar amount on the vendor invoice",
    "Freight": "Freight charge on the invoice",
    "total_item_quantity": "Sum of purchase-order item quantities",
    "total_item_dollars": "Sum of purchase-order item dollar amounts",
}

_model = None
_scaler = None


def get_feature_schema() -> list[dict[str, str]]:
    """Return form field metadata for the invoice prediction UI."""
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
    """Load (and cache) the trained Random Forest classifier."""
    global _model
    if _model is None:
        path = Path(model_path)
        if not path.exists():
            raise FileNotFoundError(f"Invoice model not found: {path}")
        _model = joblib.load(path)
    return _model


def load_scaler(scaler_path: Path | str = SCALER_PATH):
    """Load (and cache) the saved StandardScaler."""
    global _scaler
    if _scaler is None:
        path = Path(scaler_path)
        if not path.exists():
            raise FileNotFoundError(f"Scaler not found: {path}")
        _scaler = joblib.load(path)
    return _scaler


def _validate_and_build_frame(input_data: dict[str, Any]) -> pd.DataFrame:
    """Validate required features and build a single-row DataFrame."""
    missing = [col for col in FEATURE_COLUMNS if col not in input_data]
    if missing:
        raise ValueError(f"Missing required features: {', '.join(missing)}")

    row = {}
    for col in FEATURE_COLUMNS:
        try:
            row[col] = float(input_data[col])
        except (TypeError, ValueError) as exc:
            raise ValueError(f"Invalid numeric value for '{col}'") from exc

    return pd.DataFrame([row], columns=FEATURE_COLUMNS)


def predict_invoice_flag(input_data: dict[str, Any]) -> dict[str, Any]:
    """
    Predict whether an invoice should be flagged for manual approval.

    Args:
        input_data: Mapping of feature name -> value.

    Returns:
        Dictionary with prediction label, flag, confidence, and probabilities.
    """
    model = load_model()
    scaler = load_scaler()

    input_df = _validate_and_build_frame(input_data)
    input_scaled = scaler.transform(input_df)

    prediction = int(model.predict(input_scaled)[0])
    probabilities = model.predict_proba(input_scaled)[0]

    confidence = float(max(probabilities)) * 100.0
    flagged = prediction == 1

    return {
        "success": True,
        "module": "invoice",
        "prediction": prediction,
        "flagged": flagged,
        "label": (
            "Flag for Manual Approval"
            if flagged
            else "Auto-Approve (No Flag)"
        ),
        "confidence": round(confidence, 2),
        "probability_no_flag": round(float(probabilities[0]) * 100.0, 2),
        "probability_flag": round(float(probabilities[1]) * 100.0, 2),
        "inputs": input_df.iloc[0].to_dict(),
        "message": (
            "Invoice is recommended for manual review."
            if flagged
            else "Invoice appears consistent and can proceed without flagging."
        ),
    }
