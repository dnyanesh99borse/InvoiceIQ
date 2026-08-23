"""
AI-Driven Freight Cost Prediction & Vendor Invoice Intelligence Portal

Flask application that serves two ML modules using pre-trained .pkl models:
  1. Invoice Manual Approval Prediction
  2. Freight Cost Prediction
"""

from __future__ import annotations

from flask import Flask, flash, redirect, render_template, request, url_for

from utils.freight_predict import get_feature_schema as freight_schema
from utils.freight_predict import predict_freight_cost
from utils.invoice_predict import get_feature_schema as invoice_schema
from utils.invoice_predict import predict_invoice_flag

app = Flask(__name__)
app.secret_key = "freight-invoice-intelligence-portal-2026"


# ---------------------------------------------------------------------------
# Routes
# ---------------------------------------------------------------------------


@app.route("/")
def home():
    """Main dashboard with project overview and business impact."""
    return render_template(
        "home.html",
        active_page="home",
        invoice_fields=invoice_schema(),
        freight_fields=freight_schema(),
    )


@app.route("/invoice", methods=["GET", "POST"])
def invoice():
    """Invoice Manual Approval Prediction module."""
    fields = invoice_schema()
    form_values = {field["name"]: "" for field in fields}

    if request.method == "POST":
        form_values = {
            field["name"]: request.form.get(field["name"], "").strip()
            for field in fields
        }

        # Basic presence validation
        empty = [name for name, value in form_values.items() if value == ""]
        if empty:
            flash(
                "Please fill in all required fields before predicting.",
                "danger",
            )
            return render_template(
                "invoice.html",
                active_page="invoice",
                fields=fields,
                form_values=form_values,
            )

        try:
            result = predict_invoice_flag(form_values)
            return render_template(
                "result.html",
                active_page="invoice",
                result=result,
                back_url=url_for("invoice"),
                back_label="Back to Invoice Prediction",
            )
        except (ValueError, FileNotFoundError) as exc:
            flash(str(exc), "danger")
        except Exception as exc:  # noqa: BLE001 — surface unexpected errors
            flash(f"Prediction failed: {exc}", "danger")

    return render_template(
        "invoice.html",
        active_page="invoice",
        fields=fields,
        form_values=form_values,
    )


@app.route("/freight", methods=["GET", "POST"])
def freight():
    """Freight Cost Prediction module."""
    fields = freight_schema()
    form_values = {field["name"]: "" for field in fields}

    if request.method == "POST":
        form_values = {
            field["name"]: request.form.get(field["name"], "").strip()
            for field in fields
        }

        empty = [name for name, value in form_values.items() if value == ""]
        if empty:
            flash(
                "Please fill in all required fields before predicting.",
                "danger",
            )
            return render_template(
                "freight.html",
                active_page="freight",
                fields=fields,
                form_values=form_values,
            )

        try:
            result = predict_freight_cost(form_values)
            return render_template(
                "result.html",
                active_page="freight",
                result=result,
                back_url=url_for("freight"),
                back_label="Back to Freight Prediction",
            )
        except (ValueError, FileNotFoundError) as exc:
            flash(str(exc), "danger")
        except Exception as exc:  # noqa: BLE001
            flash(f"Prediction failed: {exc}", "danger")

    return render_template(
        "freight.html",
        active_page="freight",
        fields=fields,
        form_values=form_values,
    )


@app.route("/business-impact")
def business_impact():
    """Business impact summary page."""
    return render_template("home.html", active_page="business", scroll_to="business-impact")


@app.route("/about")
def about():
    """About project page."""
    return render_template("home.html", active_page="about", scroll_to="about-project")


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5050, debug=True)
