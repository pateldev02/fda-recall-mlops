# FDA Recall Severity Classification — MLOps Project

**Johns Hopkins University | AI/ML Ops | Fall 2026**

**Team A:** Dev Patel and Julie Ezell

## 1. Project Overview

This project uses machine learning to estimate the severity classification of FDA food recalls based on a product description and a reason for recall.

The application predicts one of three categories:

| FDA Class | Severity | Description |
|---|---|---|
| Class I | High | Reasonable probability of serious adverse health consequences or death. |
| Class II | Moderate | Temporary or medically reversible adverse health consequences, or a remote probability of serious consequences. |
| Class III | Low | Adverse health consequences are unlikely. |

Our objective is to demonstrate the complete machine learning and MLOps workflow, including:

- Downloading historical FDA recall data.
- Cleaning and preparing text data.
- Training and comparing classification models.
- Tracking experiments using MLflow.
- Saving and reusing the selected model.
- Building a REST API using FastAPI.
- Creating a user-friendly prediction interface.
- Containerizing the application using Docker.
- Deploying the application to Render.
- Monitoring basic prediction activity.

**Important:** The application is an educational decision-support tool. It does not issue official FDA classifications or determine whether a product should be recalled.

---

## 2. How to Use This Project

There are three ways to use the application.

| Method | Recommended For | Requirements |
|---|---|---|
| Live website | Users, reviewers, professors | Web browser |
| Docker | Developers and reproducibility testing | Git and Docker Desktop |
| Local Python | Model training and development | Git, Python, VS Code/Jupyter |

### Option A — Use the Live Application

This is the easiest option.

**Live Application:** Add the verified Render URL here.

1. Open the deployed application in a browser.
2. Enter the **Product Description**.
3. Enter the **Reason for Recall**.
4. Click **Predict Classification**.
5. Review the predicted class and severity indicator.
6. Expand **View Detailed Results** to inspect class probabilities and model information.
7. Click **Clear** to begin another prediction.

No Python installation, Docker setup, or GitHub access is required for regular users.

The application returns a prediction using the trained machine learning model. Its probabilities are model estimates and should not be interpreted as calibrated real-world health risks.

---

## 3. Project Structure

```text
fda-recall-mlops/
│
├── .github/                    # GitHub configuration, if used
├── data/                       # Downloaded FDA dataset
├── models/
│   └── fda_recall_model.joblib # Saved trained model
├── notebooks/
│   └── fda_recall.ipynb        # Model development notebook
├── api.py                      # FastAPI service and homepage
├── Dockerfile                  # Docker image instructions
├── compose.yaml                # Docker service configuration
├── .dockerignore               # Docker build exclusions
├── .gitignore                  # Git exclusions
├── requirements.txt            # Python dependencies
└── README.md                   # Project documentation
```

Additional local files may include:

- `venv/` — Local Python virtual environment.
- `mlflow_fda.db` — Local MLflow experiment database.
- `mlruns/` — Local MLflow artifacts.
- `__pycache__/` — Automatically generated Python cache.

These local files are not necessarily included in GitHub.

---

## 4. Option B — Run the Application Using Docker

Docker is the recommended approach for running the project locally without manually installing Python packages.

### Prerequisites

Install:

1. [Git](https://git-scm.com/downloads)
2. [Docker Desktop](https://www.docker.com/products/docker-desktop/)

On Windows, Docker Desktop should be running with its Linux container engine available.

### Step 1 — Clone the GitHub Repository

Open PowerShell or the VS Code terminal:

```powershell
git clone https://github.com/pateldev02/fda-recall-mlops.git
cd fda-recall-mlops
```

This downloads the project files to your computer.

**Important:** Confirm that the trained model exists at:

`models/fda_recall_model.joblib`

The API cannot start without this file. If the model is not included in the repository, obtain it from the project team or generate it using the training notebook before continuing.

### Step 2 — Verify Docker Desktop

Start Docker Desktop.

Run:

```powershell
docker --version
docker compose version
docker info
```

The `docker info` command should show both Client and Server details.

To test whether Docker can start a container:

```powershell
docker run --rm hello-world
```

A successful test displays a message beginning with:

`Hello from Docker!`

### Step 3 — Validate the Docker Configuration

From the project root, run:

```powershell
docker compose config
```

This checks the Compose configuration.

Also ensure the following files exist:

```powershell
Test-Path .\Dockerfile
Test-Path .\compose.yaml
Test-Path .\requirements.txt
Test-Path .\models\fda_recall_model.joblib
```

All four checks should return `True`.

### Step 4 — Build and Start the Application

Run:

```powershell
docker compose up --build -d
```

Docker will:

1. Read the `Dockerfile`.
2. Create a Linux-based Python environment.
3. Install dependencies from `requirements.txt`.
4. Copy the FastAPI application and trained model into the image.
5. Create and start the application container.
6. Make the application available on port 8000.

The first build may require additional time because Docker must download and install dependencies.

### Step 5 — Verify the Container

Run:

```powershell
docker compose ps
```

The application service should show a running status.

To view recent logs:

```powershell
docker compose logs --tail 30
```

### Step 6 — Open the Application

Navigate to:

**http://127.0.0.1:8000/**

The FDA Food Recall Classification homepage should appear.

Enter a product description and recall reason, then click **Predict Classification**.

### Step 7 — Stop the Application

To stop and remove the Compose container:

```powershell
docker compose down
```

To start it again without rebuilding:

```powershell
docker compose up -d
```

To rebuild after changing application code or dependencies:

```powershell
docker compose up --build -d
```

**Note:** You do not need to activate a Python virtual environment when using Docker.

---

## 5. Option C — Local Python Development

This option is intended for developers working with the notebook, modifying the API, or retraining models.

### Prerequisites

- Python 3.13
- Git
- VS Code with Python and Jupyter extensions, or another Jupyter-compatible environment

### Step 1 — Clone the Repository

```powershell
git clone https://github.com/pateldev02/fda-recall-mlops.git
cd fda-recall-mlops
```

### Step 2 — Create One Virtual Environment

```powershell
python -m venv venv
```

Activate it in Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

The terminal should now show `(venv)`.

We use only one project virtual environment named `venv`.

### Step 3 — Install Dependencies

```powershell
python -m pip install -r requirements.txt
```

The requirements file includes packages for data analysis, machine learning, MLflow, Jupyter, and the FastAPI service.

### Step 4 — Open the Notebook

In VS Code:

1. Open the `fda-recall-mlops` folder.
2. Open `notebooks/fda_recall.ipynb`.
3. Click **Select Kernel**.
4. Select the Python interpreter from `venv\Scripts\python.exe`.
5. Run the notebook cells sequentially.

The notebook handles data collection, model development, evaluation, and model saving.

An internet connection is required when downloading the openFDA data.

### Step 5 — Run FastAPI Locally

Ensure `models/fda_recall_model.joblib` exists.

Start the application:

```powershell
python -m uvicorn api:app --reload
```

Open:

**http://127.0.0.1:8000/**

The `--reload` option automatically restarts the development server when the API source code changes. It is intended for local development, not production deployment.

To stop the server, press `Ctrl+C`.

**Avoid running the local Uvicorn server and Docker container on port 8000 at the same time.**

---

## 6. Sample Inputs for Testing

The examples below are hypothetical scenarios for testing the user interface and model behavior.

**The expected categories are illustrative, not guaranteed predictions.** The model may produce different classifications based on the patterns learned from historical data.

### Example 1 — Potentially High Severity

**Product Description**

```text
Ready-to-eat packaged chicken salad distributed to retail grocery stores.
```

**Reason for Recall**

```text
Potential contamination with Listeria monocytogenes, which can cause serious or fatal infections, particularly in vulnerable individuals.
```

Illustrative category: **Class I — High Severity**

### Example 2 — Potentially Moderate Severity

**Product Description**

```text
Packaged snack crackers distributed to retail stores.
```

**Reason for Recall**

```text
Incorrect ingredient labeling may result in temporary or medically reversible adverse health consequences.
```

Illustrative category: **Class II — Moderate Severity**

### Example 3 — Potentially Low Severity

**Product Description**

```text
Bottled fruit-flavored beverage sold in retail stores.
```

**Reason for Recall**

```text
Incorrect net quantity declaration on product packaging. No adverse health consequences are expected from consumption.
```

Illustrative category: **Class III — Low Severity**

### How to Test

1. Open the application homepage.
2. Copy one Product Description into the first field.
3. Copy its Reason for Recall into the second field.
4. Click **Predict Classification**.
5. Observe the class and severity label.
6. Expand **View Detailed Results** to inspect all class probabilities.
7. Repeat with the remaining examples.

Do not assume that the model will match every illustrative category. An unexpected prediction is an opportunity to discuss the model's limitations.

---

## 7. REST API — GET and POST

The application uses FastAPI to expose REST endpoints.

### GET Endpoints

GET requests retrieve information from the application.

| Endpoint | Purpose |
|---|---|
| `/` | Displays the web interface |
| `/health` | Checks service availability |
| `/model-info` | Returns model details |
| `/monitoring` | Returns basic prediction statistics |
| `/docs` | Displays interactive API documentation |

Examples:

**Health check**

Open:

`http://127.0.0.1:8000/health`

Expected response:

```json
{
  "status": "healthy"
}
```

**Model information**

Open:

`http://127.0.0.1:8000/model-info`

The response includes model metadata and available classification labels.

**Monitoring**

Open:

`http://127.0.0.1:8000/monitoring`

The endpoint displays information such as:

- Model version
- Total prediction requests processed
- Number of predictions by FDA class

Current monitoring is intended for demonstration. In-memory counters reset when the application restarts and are not shared across multiple server processes.

### POST Endpoint

`POST /predict` accepts a JSON request containing product and recall information and returns the machine learning prediction.

Example request:

```json
{
  "product_type": "Food",
  "product_description": "Ready-to-eat chicken salad",
  "reason_for_recall": "Potential Listeria monocytogenes contamination"
}
```

Example response structure:

```json
{
  "predicted_class": "Class I",
  "probabilities": {
    "Class I": 0.54,
    "Class II": 0.42,
    "Class III": 0.04
  },
  "model_version": "1.0.0"
}
```

The probability values above are illustrative and not actual results from a specific API request.

The model uses `product_description` and `reason_for_recall` as predictive inputs. The API accepts `product_type`, but it is not currently used as a model feature.

### Test POST Using FastAPI Swagger UI

No Postman installation is required.

1. Open `http://127.0.0.1:8000/docs`.
2. Find **POST /predict**.
3. Click **Try it out**.
4. Enter the sample JSON request.
5. Click **Execute**.
6. Review the HTTP status code and JSON response.

This demonstrates direct REST API consumption independent of the homepage.

### Test POST Using PowerShell

You can also call the endpoint directly:

```powershell
$body = @{
    product_type = "Food"
    product_description = "Ready-to-eat chicken salad"
    reason_for_recall = "Potential Listeria contamination"
} | ConvertTo-Json

Invoke-RestMethod `
    -Uri "http://127.0.0.1:8000/predict" `
    -Method Post `
    -ContentType "application/json" `
    -Body $body
```

For the deployed version, replace `http://127.0.0.1:8000` with the verified Render service URL.

---

## 8. Dataset and Model Development

### Data Source

The project uses the official [openFDA Food Enforcement API](https://open.fda.gov/apis/food/enforcement/).

The dataset includes historical food recall reports with fields such as:

- Product description
- Reason for recall
- FDA classification
- Recall number
- Event identifier
- Reporting date

### Data Processing

The notebook:

1. Downloads the FDA Food Enforcement records.
2. Examines missing values, duplicates, and class distribution.
3. Retains valid Class I, II, and III records.
4. Combines product descriptions and recall reasons into text inputs.
5. Creates group-aware train, validation, and test splits using recall event identifiers.
6. Converts text into TF-IDF features.

The grouped split helps prevent records belonging to the same recall event from appearing in different evaluation partitions.

### Models Evaluated

| Model | Validation Accuracy | Macro F1 | Class I Recall |
|---|---:|---:|---:|
| Majority Class | 0.4501 | 0.2069 | 0.0000 |
| Multinomial Naive Bayes | 0.6925 | 0.4787 | 0.7586 |
| Logistic Regression | 0.7120 | 0.6286 | 0.8327 |
| Linear SVM | 0.7095 | 0.6076 | 0.8216 |

**Selected Model:** Logistic Regression with balanced class weights and TF-IDF features.

The model was selected based on its overall validation performance and its ability to identify Class I recalls.

The final model pipeline was trained on the combined training and validation data and evaluated against the held-out test set.

### Saved Model

The saved pipeline is located at:

`models/fda_recall_model.joblib`

It includes both TF-IDF text transformation and Logistic Regression classification, so the API can use the complete pipeline without manually recreating the features.

---

## 9. MLflow Experiment Tracking

MLflow is used to record model experiments, parameters, evaluation metrics, and artifacts.

The development environment uses a local SQLite tracking database.

To open MLflow from the project root, run:

```powershell
python -m mlflow ui --backend-store-uri sqlite:///mlflow_fda.db --port 5000
```

Then open:

**http://127.0.0.1:5000/**

The MLflow interface can be used to inspect experiment runs and compare model performance.

**Note:** The local MLflow database and experiment artifacts are development records. They may not be included in a fresh GitHub clone. The deployed inference application does not require an MLflow server to run.

---

## 10. Deployment Architecture

The deployed application follows this workflow:

```text
User / Web Browser
        |
        v
FastAPI Homepage
        |
        | POST /predict
        v
FastAPI Prediction Endpoint
        |
        v
Saved TF-IDF + Logistic Regression Pipeline
        |
        v
Predicted FDA Recall Class
        |
        v
Severity Label + Class Probabilities
        |
        v
Response Displayed to User
```

### Docker

Docker packages the API, its Python dependencies, and the trained model into a container.

### Render

Render hosts the Dockerized application and provides a public HTTPS address.

Once deployed, users can access the application without running Docker locally.

For developers, changes pushed to the connected GitHub branch can trigger a new deployment when automatic deployments are enabled.

---

## 11. Troubleshooting

### Docker Engine Is Not Running

Possible error:

```text
The system cannot find the file specified:
dockerDesktopLinuxEngine
```

**Solution:** Start Docker Desktop and confirm that the Linux Docker Engine is running.

Verify using:

```powershell
docker info
```

### Dockerfile Not Found

Possible error:

```text
failed to read dockerfile:
open Dockerfile: no such file or directory
```

**Solution:** Confirm that the file is named exactly `Dockerfile`, without an extension, and that it is located in the repository root beside `compose.yaml`.

### Windows-Only Dependencies Fail in Docker

Some development dependencies, such as `pywin32` and `pywinpty`, only work on Windows.

When using one shared requirements file, these packages need platform conditions so Linux Docker builds skip them.

For example:

```text
pywin32==312; sys_platform == "win32"
```

Preserve the package versions used by the project environment.

### Model File Is Missing

Possible error:

```text
FileNotFoundError:
models/fda_recall_model.joblib
```

**Solution:** Confirm that the saved trained model is available in the `models/` directory before building or running the application.

### Port 8000 Is Already in Use

This may occur if the local Uvicorn server or another container is already running.

Stop the conflicting service before starting Docker.

To inspect containers:

```powershell
docker ps
```

### Application Does Not Start

Inspect Docker logs:

```powershell
docker compose logs --tail 50
```

Check for dependency installation errors, model-loading errors, or runtime exceptions.

### Render Application Is Slow to Open

Free hosting services may enter an idle state after inactivity. The application may take additional time to respond when it starts again.

Check the Render service dashboard and deployment logs if the application fails to become available.

### Notebook Outputs Are Visible on GitHub

Jupyter notebook files can contain saved outputs, graphs, and execution counts.

The project uses `nbstripout` to keep notebook code and Markdown while removing outputs from staged Git commits.

To configure it locally:

```powershell
nbstripout --install
```

This does not automatically remove outputs from historical Git commits.

---

## 12. Project Status

| Component | Status |
|---|---|
| FDA Data Collection | Complete |
| Data Validation and EDA | Complete |
| Text Preprocessing and TF-IDF | Complete |
| Model Training and Comparison | Complete |
| Hyperparameter Tuning | Complete |
| MLflow Experiment Tracking | Complete |
| Final Model Saving | Complete |
| FastAPI GET and POST Endpoints | Complete |
| Web Prediction Interface | Complete |
| Docker Containerization | Complete |
| Render Cloud Deployment | Complete |
| Basic Inference Monitoring | Implemented for demonstration |

---

## 13. Limitations and Future Improvements

Current limitations include:

- Predictions are based on historical recall descriptions and reasons.
- The model may misclassify unfamiliar or ambiguous recall situations.
- Prediction probabilities are not calibrated measures of actual risk.
- Monitoring currently tracks basic usage rather than predictive accuracy or model drift.
- Official FDA classification requires a broader regulatory and scientific assessment.

Possible future improvements:

- Automated dataset updates and retraining.
- Better probability calibration.
- Persistent monitoring and drift detection.
- Model registry and automated version management.
- Additional data sources and improved generalization.

---

## 14. Educational Disclaimer

This project was developed for academic purposes at Johns Hopkins University.

It is not affiliated with or endorsed by the U.S. Food and Drug Administration. It does not replace FDA decisions, medical judgment, regulatory review, or formal product safety assessment.

**Data Source:** [openFDA](https://open.fda.gov/)