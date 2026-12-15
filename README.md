# FDA Recall Severity Classification

**Johns Hopkins University | AI/ML Ops | Fall 2026**

**Team A**

## Project Overview

This project uses machine learning to estimate FDA Food Recall severity (Class I, II, or III) based on product descriptions and recall reasons from the publicly available openFDA Food Enforcement dataset.

The objective is to develop a reproducible machine learning pipeline and demonstrate the MLOps lifecycle.

## Dataset

**Source:** [openFDA Food Enforcement Reports](https://open.fda.gov/apis/food/enforcement/)

The dataset contains historical FDA food recall records, including product descriptions, recall reasons, classifications, and recall dates.

## Models Evaluated

We trained and compared four classification approaches:

1. Majority-Class Baseline
2. Multinomial Naive Bayes
3. Logistic Regression with TF-IDF
4. Linear SVM with TF-IDF

**Selected Model:** Logistic Regression

The model was selected based on validation performance, interpretability, and suitability for deployment.

### Model Performance (Validation)

| Model | Accuracy | Macro F1 | Class I Recall |
|---|---:|---:|---:|
| Majority Class | 0.4501 | 0.2069 | 0.0000 |
| Naive Bayes | 0.6925 | 0.4787 | 0.7586 |
| Logistic Regression | 0.7120 | 0.6286 | 0.8327 |
| Linear SVM | 0.7095 | 0.6076 | 0.8216 |

## Technologies

- Python
- Jupyter Notebook
- pandas and scikit-learn
- TF-IDF
- MLflow
- Git and GitHub

## Project Structure

```text
fda-recall-mlops/
├── notebooks/
│   └── fda_recall.ipynb
├── data/
├── models/
├── requirements.txt
├── .gitignore
└── README.md
```

## Setup and Execution

**1. Clone the repository**

```powershell
git clone https://github.com/pateldev02/fda-recall-mlops.git
cd fda-recall-mlops
```

**2. Create a virtual environment**

```powershell
python -m venv venv
```

**3. Install dependencies**

```powershell
.\venv\Scripts\python.exe -m pip install -r requirements.txt
```

**4. Run the notebook**

Open `notebooks/fda_recall.ipynb` in VS Code and select the Python interpreter from `venv\Scripts\python.exe` as the notebook kernel.

Run the cells sequentially. An internet connection is required to retrieve the FDA dataset.

## Work Completed

- Data ingestion and validation
- Exploratory data analysis
- Data preprocessing and TF-IDF feature engineering
- Model training, comparison, and hyperparameter tuning
- MLflow experiment tracking, final model evaluation, and model saving

## Next Steps

- Develop a REST API using FastAPI.
- Containerize the application using Docker.
- Deploy the model and demonstrate API consumption.
- Implement basic monitoring and model version management.

## Disclaimer

This project is intended for educational purposes. Model predictions are estimates based on historical FDA recall records and do not replace official FDA recall classifications.