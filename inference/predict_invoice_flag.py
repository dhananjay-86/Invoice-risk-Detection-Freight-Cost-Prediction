from pathlib import Path

import joblib
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = REPO_ROOT / "invoice_flagging" / "models" / "predict_flag_invoice.pkl"
SCALER_PATH = REPO_ROOT / "invoice_flagging" / "models" / "scaler.pkl"


def load_model(model_path: Path = MODEL_PATH):
    """
    Load trained classifier model.
    """

    with open(model_path, "rb") as f:
        model = joblib.load(f)

    return model


def load_scaler(scaler_path: Path = SCALER_PATH):
    """
    Load the feature scaler used during training.
    """

    with open(scaler_path, "rb") as f:
        scaler = joblib.load(f)

    return scaler


def predict_invoice_flag(input_data):
    """
    Predict invoice flag for new vendor invoices.

    Parameters
    ----------
    input_data : dict

    Returns
    -------
    pd.DataFrame with predicted flag
    """

    model = load_model()
    scaler = load_scaler()

    input_df = pd.DataFrame(input_data)

    scaled_features = scaler.transform(input_df)
    input_df["Predicted_Flag"] = model.predict(scaled_features)

    return input_df


if __name__ == "__main__":

    # Example inference run (local testing)
    sample_data = {
        "invoice_quantity": [12, 6],
        "Freight": [150.0, 40.0],
        "days_po_to_invoice": [7, 3],
        "days_to_pay": [20, 10],
        "total_brands": [4, 2],
        "total_item_quantity": [120, 30]
    }

    prediction = predict_invoice_flag(sample_data)

    print(prediction)