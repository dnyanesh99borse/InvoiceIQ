from pathlib import Path

import joblib
import pandas as pd

# Paths (relative to project root, portable across machines/OSes)
PROJECT_ROOT = Path(__file__).resolve().parent.parent
MODEL_PATH = PROJECT_ROOT / "models" / "predict_flag_invoice.pkl"
SCALER_PATH = PROJECT_ROOT / "models" / "scaler.pkl"


def load_model(model_path=MODEL_PATH):
    """
    Load trained Random Forest model.
    """
    return joblib.load(model_path)


def load_scaler(scaler_path=SCALER_PATH):
    """
    Load saved StandardScaler.
    """
    return joblib.load(scaler_path)


def predict_freight_cost(input_data):
    """
    Predict Invoice Flag.
    """

    # Load model and scaler
    model = load_model()
    scaler = load_scaler()

    # Create DataFrame
    input_df = pd.DataFrame(input_data)

    # Scale the features
    input_scaled = scaler.transform(input_df)

    # Predict
    prediction = model.predict(input_scaled)

    # Add prediction to DataFrame
    input_df["Predicted_Flag"] = prediction

    return input_df


if __name__ == "__main__":

    # Sample Input
    sample_data = {
        "invoice_quantity": [100],
        "invoice_dollars": [18500],
        "Freight": [250],
        "total_item_quantity": [100],
        "total_item_dollars": [18500]
    }

    result = predict_freight_cost(sample_data)

    print(result)