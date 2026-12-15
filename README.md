# FDA Recall Severity Classification

**Johns Hopkins University | AI/ML Ops | Fall 2026**

**Team A** 

## 1. Project Overview

This project uses machine learning to estimate FDA Food Recall severity classifications (Class I, II, or III) from product descriptions and recall reasons.

The project demonstrates the machine learning lifecycle, including data ingestion, preprocessing, model evaluation, experiment tracking, REST API development, and Docker containerization.

**Disclaimer:** This is an educational decision-support application. Predictions are not official FDA classifications.

## 2. Dataset

**Source:** [openFDA Food Enforcement Reports](https://open.fda.gov/apis/food/enforcement/)

The dataset contains historical FDA food recall records, including:

- Product descriptions
- Reasons for recall
- FDA recall classifications
- Recall dates and identification numbers

The notebook downloads the data from openFDA and prepares it for machine learning.

## 3. Machine Learning Approach

We use product descriptions and recall reasons as text inputs.

**Methods:**
- Text preprocessing and TF-IDF feature extraction
- Group-aware training, validation, and test splits
- Classification model comparison
- Hyperparameter tuning
- MLflow experiment tracking

### Models Evaluated

| Model | Validation Accuracy | Macro F1 | Class I Recall |
|---|---:|---:|---:|
| Majority Class Baseline | 0.4501 | 0.2069 | 0.0000 |
| Multinomial Naive Bayes | 0.6925 | 0.4787 | 0.7586 |
| Logistic Regression | 0.7120 | 0.6286 | 0.8327 |
| Linear SVM | 0.7095 | 0.6076 | 0.8216 |

**Selected Model:** Logistic Regression with TF-IDF and balanced class weights.

The final model was trained using the training and validation datasets and evaluated separately on a held-out test dataset.

The trained pipeline is saved as `models/fda_recall_model.joblib`.

## 4. Technologies

- Python
- pandas and scikit-learn
- Jupyter Notebook
- MLflow
- FastAPI
- Docker and Docker Compose
- Git and GitHub

## 5. Project Structure

```text
fda-recall-mlops/
├── notebooks/
│   └── fda_recall.ipynb
├── data/
│   └── fda_food_recalls.csv
├── models/
│   └── fda_recall_model.joblib
├── api.py
├── Dockerfile
├── compose.yaml
├── .dockerignore
├── .gitignore
├── requirements.txt
└── README.md
```

Some directories and locally generated files are excluded from GitHub using `.gitignore`.

## 6. Running the Application Using Docker

**Recommended for users who only want to test predictions.**

### Prerequisites

- Git
- Docker Desktop with the Docker Engine running
- The trained model file at `models/fda_recall_model.joblib`

### Step 1 — Clone the repository

```powershell
git clone https://github.com/pateldev02/fda-recall-mlops.git
cd fda-recall-mlops
```

### Step 2 — Start the application

```powershell
docker compose up --build
```

Docker builds and starts the FastAPI application.

### Step 3 — Open the application

In your browser, navigate to:

**http://127.0.0.1:8000/**

Enter the Product Description and Reason for Recall, then click **Predict Classification**.

The application displays:

- Predicted recall class
- Severity level (High, Moderate, or Low)
- Brief classification explanation
- Expandable results with estimated probabilities

### Step 4 — Stop the application

Press `Ctrl+C` in the terminal.

To remove the stopped Compose container:

```powershell
docker compose down
```

**Note:** Docker requires the saved model file. If it is not included in the repository, obtain it from the project team or generate it by running the training notebook before building.

## 7. Running Locally Without Docker

For developers who want to work on the notebook or API:

### Step 1 — Create a virtual environment

```powershell
python -m venv venv
```

### Step 2 — Install dependencies

```powershell
.\venv\Scripts\python.exe -m pip install -r requirements.txt
```

### Step 3 — Run the API

```powershell
.\venv\Scripts\python.exe -m uvicorn api:app --reload
```

Open:

**http://127.0.0.1:8000/**

For notebook development, open `notebooks/fda_recall.ipynb` in VS Code and select the Python interpreter inside `venv`.

An internet connection is required when downloading the FDA dataset.

## 8. Sample Inputs for Testing

The following examples are hypothetical and intended for application testing. Actual predictions depend on the trained model and may differ from the expected severity illustrated below.

### Example 1 — Potentially High Severity (Class I)

**Product Description:**

> Ready-to-eat packaged chicken salad distributed to retail grocery stores.

**Reason for Recall:**

> Product may be contaminated with Listeria monocytogenes, which can cause serious or potentially fatal infections in vulnerable individuals.

**Illustrative severity:** High — Class I

### Example 2 — Potentially Moderate Severity (Class II)

**Product Description:**

> Packaged snack crackers sold in retail stores.

**Reason for Recall:**

> Product may contain undeclared wheat due to a labeling error. Exposure may cause temporary adverse health consequences in susceptible consumers.

**Illustrative severity:** Moderate — Class II

### Example 3 — Potentially Low Severity (Class III)

**Product Description:**

> Bottled fruit-flavored beverage distributed to retail stores.

**Reason for Recall:**

> Product packaging contains an incorrect net quantity declaration. No health hazard is expected from consumption.

**Illustrative severity:** Low — Class III

**Important:** These examples are not guaranteed to produce the indicated classes. FDA classifications depend on the circumstances and health risks of each recall. The model estimates a category using patterns learned from historical reports.

## 9. REST API

The application exposes the following endpoints:

| Endpoint | Method | Description |
|---|---|---|
| `/` | GET | Prediction interface |
| `/predict` | POST | Generate recall classification |
| `/health` | GET | Check API availability |
| `/model-info` | GET | View model information |
| `/docs` | GET | Interactive API documentation |

### Example API Request

**POST** `http://127.0.0.1:8000/predict`

```json
{
  "product_type": "Food",
  "product_description": "Ready-to-eat chicken salad",
  "reason_for_recall": "Potential Listeria monocytogenes contamination"
}
```

The API returns the predicted class, estimated probabilities for each class, and model version.

Currently, predictions use the product description and recall reason. The `product_type` field is accepted but is not a model feature.

## 10. Project Progress

| Phase | Status |
|---|---|
| Data Ingestion | Completed |
| Exploratory Data Analysis | Completed |
| Preprocessing and Feature Engineering | Completed |
| Model Training and Evaluation | Completed |
| MLflow Experiment Tracking | Completed |
| FastAPI and Web Interface | Completed |
| Docker Containerization | Completed |
| Cloud Deployment | Planned |
| Monitoring and Model Versioning | Planned |
