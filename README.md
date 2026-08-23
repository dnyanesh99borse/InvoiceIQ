<div align="center">

# 🧾 InvoiceIQ

### AI-Driven Freight Cost Prediction & Vendor Invoice Intelligence Portal

A production-ready Flask web application that puts two trained machine learning models to work — flagging risky vendor invoices for manual approval and estimating freight cost straight from the invoice amount.

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.x-000000?logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-1.4%2B-F7931E?logo=scikitlearn&logoColor=white)](https://scikit-learn.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](#license)

[Overview](#-overview) • [Features](#-features) • [Architecture](#-architecture) • [Getting Started](#-getting-started) • [Usage](#-usage--sample-io) • [Project Structure](#-project-structure) • [Models](#-model-details)

</div>

---

## 📌 Overview

**InvoiceIQ** is an enterprise-style intelligence portal built for finance and procurement teams who need fast, explainable signals on vendor invoices. It wraps two **already-trained** ML models behind a clean Flask dashboard so business users can get predictions without touching a notebook:

| Module | Problem it solves | Model |
|---|---|---|
| 🚩 **Invoice Manual Approval Prediction** | Should this invoice be auto-approved or routed for manual review? | Random Forest Classifier + StandardScaler |
| 🚚 **Freight Cost Prediction** | What freight cost should we expect for a given invoice amount? | Linear Regression |

> **Important:** InvoiceIQ performs **inference only**. Models are trained offline (see `NoteBooks/` and the `freight_cost_prediction/` / `invoice_flagging/` pipelines) and loaded as-is via `joblib` — nothing is retrained at runtime, so predictions stay consistent with what was validated during training.

---

## ✨ Features

- 🎛️ **Two dedicated prediction modules** — Freight Cost Prediction and Invoice Manual Approval, each with server-side form validation and inline error handling
- 📊 **Confidence & probability breakdown** for invoice flagging (`predict_proba` → confidence %, P(No Flag), P(Flag))
- 💵 **Currency-formatted freight estimates** rendered directly in USD
- 🖥️ **Modern enterprise dashboard UI** — responsive sidebar navigation, gradient header, mobile-friendly top bar (Bootstrap 5 + Bootstrap Icons)
- 🧩 **Clean separation of concerns** — Flask routes (`app.py`) are decoupled from prediction logic (`utils/`) and trained artifacts (`models/`)
- 🛡️ **Defensive inference layer** — feature-order enforcement, type/range validation, and graceful error messages instead of raw stack traces
- 📓 **Full research trail included** — original training notebooks and scripts are shipped in the repo for transparency and reproducibility

---

## 🏗️ Architecture

```
                    ┌─────────────────────────┐
                    │        Browser UI        │
                    │  (Bootstrap 5 templates) │
                    └────────────┬─────────────┘
                                 │  HTTP (GET/POST)
                                 ▼
                    ┌─────────────────────────┐
                    │       Flask app.py       │
                    │   /invoice   /freight    │
                    └────────────┬─────────────┘
                                 │
                 ┌───────────────┴────────────────┐
                 ▼                                 ▼
     ┌───────────────────────┐        ┌───────────────────────┐
     │ utils/invoice_predict │        │ utils/freight_predict  │
     │  build → scale →      │        │  build → predict       │
     │  predict → explain    │        │  → format               │
     └───────────┬────────────┘        └───────────┬────────────┘
                 ▼                                  ▼
     ┌───────────────────────┐        ┌───────────────────────┐
     │ predict_flag_invoice  │        │ predict_freight_model  │
     │      .pkl + scaler.pkl│        │        .pkl             │
     └───────────────────────┘        └───────────────────────┘
```

Offline model development lives separately from the serving app:

```
NoteBooks/                     → exploratory analysis & experimentation
invoice_flagging/              → training pipeline for the flagging model
freight_cost_prediction/       → training pipeline for the freight regressor
models/                        → final serialized artifacts consumed by the app
```

---

## 🚀 Getting Started

### Prerequisites

- Python **3.10+**
- `pip`

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/dnyanesh99borse/InvoiceIQ.git
cd InvoiceIQ

# 2. (Recommended) Create a virtual environment
python -m venv venv
source venv/bin/activate      # On Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the app
python app.py
```

Then open your browser at **http://127.0.0.1:5050** (or the host/port configured in `app.py`).

### Production deployment

The app ships `gunicorn` in `requirements.txt` for production-style serving:

```bash
gunicorn -w 4 -b 0.0.0.0:8000 app:app
```

---

## 🖱️ Usage & Sample I/O

Sample inputs/outputs (also documented in [`Input_Sample.md`](./Input_Sample.md)) to sanity-check your setup:

### Module 1 — Invoice Manual Approval Prediction

**Input**

| Field | Sample A | Sample B |
|---|---:|---:|
| Invoice Quantity | 100 | 100 |
| Invoice Amount (USD) | 18,500 | 50,000 |
| Freight Cost (USD) | 250 | 250 |
| Total Item Quantity (PO) | 100 | 100 |
| Total Item Amount (USD) | 18,500 | 10,000 |

**Output**

| Field | Sample A | Sample B |
|---|---|---|
| Prediction | Auto-Approve (No Flag) | Flag for Manual Approval |
| Confidence | 54.27% | 59.33% |

### Module 2 — Freight Cost Prediction

| Input (Invoice Amount) | Output (Estimated Freight Cost) |
|---|---|
| $18,500 | $97.79 |

**Steps to reproduce:**
1. Run `python app.py`
2. Open the app in your browser
3. Navigate to the relevant module from the sidebar
4. Enter the sample values above and compare against the expected output

---

## 📁 Project Structure

```
InvoiceIQ/
├── app.py                          # Flask entry point & route handlers
├── requirements.txt                # Python dependencies
├── Input_Sample.md                 # Sample inputs/outputs for manual testing
├── README.md
│
├── templates/                      # Jinja2 HTML templates
│   ├── base.html                   # Shared layout, sidebar navigation
│   ├── home.html                   # Dashboard / model selection
│   ├── invoice.html                # Invoice prediction form
│   ├── freight.html                # Freight prediction form
│   └── result.html                 # Shared prediction result view
│
├── static/
│   ├── css/                        # Custom styling (on top of Bootstrap 5)
│   ├── js/                         # Client-side interactivity
│   └── images/
│
├── utils/                          # Inference layer (used by app.py)
│   ├── invoice_predict.py          # Loads model+scaler, validates, predicts
│   └── freight_predict.py          # Loads regressor, validates, predicts
│
├── models/                         # Serialized, pre-trained artifacts
│   ├── predict_flag_invoice.pkl    # RandomForestClassifier
│   ├── scaler.pkl                  # StandardScaler (invoice module)
│   └── predict_freight_model.pkl   # LinearRegression
│
├── invoice_flagging/                # Training pipeline (offline)
│   ├── data_preprocessing.py
│   ├── train.py
│   └── modeling_evaluation.py
│
├── freight_cost_prediction/         # Training pipeline (offline)
│   ├── data_Preprocessing.py
│   ├── Train.ipynb
│   └── Model_Evaluation.py
│
├── inference/
│   └── predict_freight.py
│
└── NoteBooks/                       # Exploratory research notebooks
    ├── invoices Flagging.ipynb
    └── Predicting Freight Cost.ipynb
```

---

## 🧠 Model Details

### 1. Invoice Manual Approval Prediction

| | |
|---|---|
| **Algorithm** | Random Forest Classifier |
| **Preprocessing** | StandardScaler |
| **Artifacts** | `models/predict_flag_invoice.pkl`, `models/scaler.pkl` |

**Input features** (order-sensitive — must match training):

| Feature | Description |
|---|---|
| `invoice_quantity` | Quantity listed on the vendor invoice |
| `invoice_dollars` | Dollar amount on the vendor invoice |
| `Freight` | Freight charge on the invoice |
| `total_item_quantity` | Aggregated purchase-order item quantity |
| `total_item_dollars` | Aggregated purchase-order item dollars |

**Output:** binary flag (`Auto-Approve` / `Flag for Manual Approval`) plus class probabilities and a confidence score derived from `predict_proba`.

### 2. Freight Cost Prediction

| | |
|---|---|
| **Algorithm** | Linear Regression |
| **Preprocessing** | None (single numeric feature) |
| **Artifact** | `models/predict_freight_model.pkl` |

**Input feature:**

| Feature | Description |
|---|---|
| `Dollars` | Total dollar amount on the vendor invoice |

**Output:** a non-negative, currency-formatted freight cost estimate (USD).

> Both inference modules (`utils/invoice_predict.py`, `utils/freight_predict.py`) cache loaded models in memory, enforce the exact feature order used at training time, and raise clear `ValueError` / `FileNotFoundError` exceptions that the Flask routes turn into user-facing flash messages.

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Backend | Flask 3.x |
| ML / Data | scikit-learn, pandas, numpy, joblib |
| Frontend | Jinja2, Bootstrap 5, Bootstrap Icons |
| Serving | Gunicorn (production) |
| Research | Jupyter Notebooks |

---

## 🗺️ Roadmap

- [ ] REST API endpoints (JSON in/out) alongside the HTML UI
- [ ] Dockerfile for one-command containerized deployment
- [ ] Batch prediction via CSV upload
- [ ] Model versioning & experiment tracking (e.g., MLflow)
- [ ] Authentication for multi-user enterprise use

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the **MIT License**. See the `LICENSE` file for details.

---

## 👤 Author

**Dnyanesh Borse**
GitHub: [@dnyanesh99borse](https://github.com/dnyanesh99borse)

---

<div align="center">
<sub>Built to turn trained ML artifacts into a real, usable decision-support tool for invoice operations.</sub>
</div>
