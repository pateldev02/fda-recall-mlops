
from pathlib import Path

import joblib
from fastapi import FastAPI
from pydantic import BaseModel, Field
from fastapi.responses import HTMLResponse

import logging
from collections import Counter
from threading import Lock


# Load the saved machine learning pipeline
BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "models" / "fda_recall_model.joblib"

model = joblib.load(MODEL_PATH)

app = FastAPI(
    title="FDA Recall Severity Classification API",
    description="Predict FDA Food Recall classification.",
    version="1.0.0"
)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("fda_recall")

prediction_counts = Counter()
prediction_lock = Lock()

MODEL_VERSION = "1.0.0"

# Request input schema
class RecallInput(BaseModel):
    product_type: str = "Food"
    product_description: str = Field(min_length=1)
    reason_for_recall: str = Field(min_length=1)


@app.get("/", response_class=HTMLResponse)
def homepage():
    return """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <title>FDA Recall Classification</title>

        <style>
            * {
                box-sizing: border-box;
            }

            body {
                font-family: Arial, sans-serif;
                background: #f5f7fa;
                color: #1f2937;
                margin: 0;
                padding: 40px 20px;
            }

            .container {
                max-width: 720px;
                margin: auto;
                background: white;
                padding: 35px;
                border-radius: 12px;
                box-shadow: 0 4px 20px rgba(0,0,0,0.06);
            }

            h1 {
                font-size: 26px;
                margin-bottom: 8px;
            }

            .subtitle {
                color: #6b7280;
                margin-bottom: 30px;
                line-height: 1.5;
            }

            label {
                display: block;
                font-weight: bold;
                margin-bottom: 8px;
            }

            textarea {
                width: 100%;
                padding: 12px;
                border: 1px solid #d1d5db;
                border-radius: 7px;
                font-size: 14px;
                font-family: inherit;
                resize: vertical;
                margin-bottom: 22px;
            }

            textarea:focus {
                border-color: #2563eb;
                outline: none;
            }

            button {
                padding: 12px 22px;
                border: none;
                border-radius: 7px;
                font-size: 14px;
                cursor: pointer;
            }

            .predict-btn {
                background: #2563eb;
                color: white;
            }

            .clear-btn {
                background: #e5e7eb;
                color: #374151;
                margin-left: 8px;
            }

            button:disabled {
                opacity: 0.6;
                cursor: wait;
            }

            .result {
                margin-top: 30px;
                padding: 22px;
                border-radius: 9px;
                border: 1px solid #e5e7eb;
                background: #f9fafb;
            }

            .result h2 {
                margin-top: 0;
                margin-bottom: 12px;
            }

            .severity {
                display: inline-block;
                padding: 7px 12px;
                border-radius: 6px;
                font-size: 13px;
                font-weight: bold;
            }

            .high {
                background: #fee2e2;
                color: #991b1b;
            }

            .moderate {
                background: #fef3c7;
                color: #92400e;
            }

            .low {
                background: #dcfce7;
                color: #166534;
            }

            .description {
                line-height: 1.5;
                margin: 16px 0;
            }

            details {
                margin-top: 20px;
                border-top: 1px solid #e5e7eb;
                padding-top: 15px;
            }

            summary {
                cursor: pointer;
                font-weight: bold;
                color: #2563eb;
            }

            pre {
                white-space: pre-wrap;
                overflow-wrap: anywhere;
                font-size: 13px;
                line-height: 1.6;
            }

            .footer {
                margin-top: 25px;
                color: #6b7280;
                font-size: 12px;
                line-height: 1.5;
            }

            .error {
                color: #b91c1c;
                margin-top: 16px;
            }

            [hidden] {
                display: none !important;
            }
        </style>
    </head>

    <body>
        <main class="container">
            <h1>FDA Food Recall Classification</h1>

            <p class="subtitle">
                Estimate the severity classification of a food recall
                using a machine learning model trained on historical
                FDA enforcement data.
            </p>

            <label for="product">Product Description</label>
            <textarea
                id="product"
                rows="3"
                placeholder="Enter the product description..."
            ></textarea>

            <label for="reason">Reason for Recall</label>
            <textarea
                id="reason"
                rows="4"
                placeholder="Enter the reason for recall..."
            ></textarea>

            <button
                id="predictBtn"
                class="predict-btn"
                onclick="predictRecall()"
            >
                Predict Classification
            </button>

            <button class="clear-btn" onclick="clearForm()">
                Clear
            </button>

            <p id="error" class="error" role="alert" hidden></p>

            <section id="result" class="result" hidden>
                <h2 id="prediction"></h2>
                <span id="severity" class="severity"></span>
                <p id="description" class="description"></p>

                <details>
                    <summary>View Detailed Results</summary>
                    <pre id="details"></pre>
                </details>
            </section>

            <p class="footer"discl>
                Team A - AI / ML Ops (635.603)
            </p>
        </main>

        <script>
            const severityInfo = {
                "Class I": {
                    label: "HIGH SEVERITY",
                    description:
                        "Reasonable probability of serious adverse " +
                        "health consequences or death.",
                    style: "high"
                },
                "Class II": {
                    label: "MODERATE SEVERITY",
                    description:
                        "Temporary or medically reversible adverse " +
                        "health consequences, or a remote probability " +
                        "of serious adverse health consequences.",
                    style: "moderate"
                },
                "Class III": {
                    label: "LOW SEVERITY",
                    description:
                        "Adverse health consequences are unlikely.",
                    style: "low"
                }
            };

            async function predictRecall() {
                const product = document.getElementById(
                    "product"
                ).value.trim();

                const reason = document.getElementById(
                    "reason"
                ).value.trim();

                const result = document.getElementById("result");
                const error = document.getElementById("error");
                const button = document.getElementById("predictBtn");

                result.hidden = true;
                error.hidden = true;

                if (!product || !reason) {
                    error.textContent =
                        "Please enter both the product description " +
                        "and reason for recall.";
                    error.hidden = false;
                    return;
                }

                button.disabled = true;
                button.textContent = "Predicting...";

                try {
                    const response = await fetch("/predict", {
                        method: "POST",
                        headers: {
                            "Content-Type": "application/json"
                        },
                        body: JSON.stringify({
                            product_type: "Food",
                            product_description: product,
                            reason_for_recall: reason
                        })
                    });

                    if (!response.ok) {
                        throw new Error(
                            "Prediction request failed."
                        );
                    }

                    const data = await response.json();
                    const info = severityInfo[data.predicted_class];

                    if (!info) {
                        throw new Error(
                            "Unknown classification returned."
                        );
                    }

                    document.getElementById(
                        "prediction"
                    ).textContent =
                        "Predicted Classification: " +
                        data.predicted_class;

                    const badge = document.getElementById(
                        "severity"
                    );

                    badge.textContent = info.label;
                    badge.className =
                        "severity " + info.style;

                    document.getElementById(
                        "description"
                    ).textContent = info.description;

                    document.getElementById(
                        "details"
                    ).textContent = JSON.stringify(
                        {
                            predicted_class: data.predicted_class,
                            probabilities: data.probabilities,
                            model_version: data.model_version
                        },
                        null,
                        2
                    );

                    result.querySelector("details").open = false;
                    result.hidden = false;

                } catch (err) {
                    error.textContent =
                        "Unable to generate prediction. " +
                        "Please check that the API is running.";
                    error.hidden = false;

                } finally {
                    button.disabled = false;
                    button.textContent = "Predict Classification";
                }
            }

            function clearForm() {
                document.getElementById("product").value = "";
                document.getElementById("reason").value = "";
                document.getElementById("result").hidden = true;
                document.getElementById("error").hidden = true;
            }
        </script>
    </body>
    </html>
    """

# Health endpoint
@app.get("/health")
def health():
    return {"status": "healthy"}


# Model information endpoint
@app.get("/model-info")
def model_info():
    return {
        "model": "Logistic Regression",
        "version": "1.0.0",
        "classes": list(model.classes_)
    }

@app.get("/monitoring")
def monitoring():
    with prediction_lock:
        counts = dict(prediction_counts)

    return {
        "model_version": MODEL_VERSION,
        "total_predictions": sum(counts.values()),
        "predictions_by_class": {
            label: counts.get(label, 0)
            for label in ["Class I", "Class II", "Class III"]
        }
    }

# Prediction endpoint
@app.post("/predict")
def predict(data: RecallInput):

    text = (
        f"Product: {data.product_description} "
        f"Recall reason: {data.reason_for_recall}"
    )

    prediction = model.predict([text])[0]
    probabilities = model.predict_proba([text])[0]

    with prediction_lock:
        prediction_counts[str(prediction)] += 1

    logger.info(
        "Prediction completed | class=%s | version=%s",
        prediction,
        MODEL_VERSION
    )

    return {
        "predicted_class": str(prediction),
        "probabilities": {
            str(label): round(float(prob), 4)
            for label, prob in zip(
                model.classes_, probabilities
            )
        },
        "model_version": "1.0.0"
    }
