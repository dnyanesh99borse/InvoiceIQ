# AI-Driven Freight Cost Prediction & Vendor Invoice Intelligence Portal

Production-ready Flask web application that wraps your existing trained machine learning models for:

1. **Freight Cost Prediction** — Linear Regression (`predict_freight_model.pkl`)
2. **Invoice Manual Approval Prediction** — Random Forest + StandardScaler (`predict_flag_invoice.pkl`, `scaler.pkl`)

Models are **not retrained**. Inference reuses the original preprocessing and feature definitions from the training notebooks and scripts.

---

## Features

- Modern enterprise-style dashboard (sidebar, cards, gradient header)
- Two prediction modules with form validation and loading spinner
- Confidence score for invoice flagging (`predict_proba`)
- Currency-formatted freight estimates (USD)
- Clean separation of routes (`app.py`) and prediction logic (`utils/`)

---

## Project Structure

```text
project/
├── app.py
├── requirements.txt
├── README.md
├── templates/
│   ├── base.html
│   ├── home.html
│   ├── invoice.html
│   ├── freight.html
│   └── result.html
├── static/
│   ├── css/
│   │   └── style.css
│   ├── js/
│   │   └── script.js
│   └── images/
├── utils/
│   ├── invoice_predict.py
│   └── freight_predict.py
└── models/
    ├── predict_flag_invoice.pkl
    ├── scaler.pkl
    └── predict_freight_model.pkl
```

---

## Model Inputs (from training)

### Invoice Manual Approval

| Feature | Description |
|---------|-------------|
| `invoice_quantity` | Quantity on vendor invoice |
| `invoice_dollars` | Dollar amount on vendor invoice |
| `Freight` | Freight charge on invoice |
| `total_item_quantity` | Aggregated PO item quantity |
| `total_item_dollars` | Aggregated PO item dollars |

Pipeline: `StandardScaler` → `RandomForestClassifier`

### Freight Cost Prediction

| Feature | Description |
|---------|-------------|
| `Dollars` | Invoice dollar amount |

Pipeline: `LinearRegression` (no scaler)

---

## Quick Start

```bash
pip install -r requirements.txt
python app.py
```

Open [http://127.0.0.1:5000](http://127.0.0.1:5000)

---

## Notes

- Ensure the `.pkl` files remain at:
  - `models/predict_flag_invoice.pkl`
  - `models/scaler.pkl`
  - `models/predict_freight_model.pkl`
- Compatible with the scikit-learn version used to train the models (1.4.x recommended).
