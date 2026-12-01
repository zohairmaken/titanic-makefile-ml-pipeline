<div align="center">

# Titanic ML Pipeline — Makefile Automation

**A dependency-driven build system for machine learning: every artifact is a Make target.**

Python · scikit-learn · GNU Make

</div>

---

## 📌 Overview

This project automates the full machine learning lifecycle on the **Titanic dataset** using a single `Makefile`. Instead of running scripts by hand, every pipeline stage — data download, preprocessing, feature engineering, training, prediction, and evaluation — is a Make **target with file dependencies**, so `make` rebuilds only the artifacts that are out of date.

That is build-system thinking applied to ML: reproducible, incremental, and auditable.

## 🚀 Quick Start

```bash
# 1. Install dependencies
make setup

# 2. Run the entire pipeline (only missing/outdated steps execute)
make all

# 3. Reset generated artifacts
make clean
```

## ⛓ Pipeline Stages

```
download → preprocess → features → train → predict → evaluate
```

| Make target | Script | Output artifact |
|---|---|---|
| `data/raw/titanic.csv` | `scripts/download_data.py` | Raw dataset |
| `data/processed/processed.csv` | `scripts/preprocess.py` | Cleaned data (imputation, encoding) |
| `features/features.csv` | `scripts/features.py` | Engineered features |
| `models/model.pkl` | `scripts/train.py` | Random Forest classifier |
| `results/predictions.csv` | `scripts/predict.py` | Held-out predictions |
| `results/metrics.txt` | `scripts/evaluate.py` | Final metrics |

Because each stage declares its upstream file as a dependency, editing one script re-runs only that stage and everything downstream.

## 📊 Results (Random Forest)

| Metric | Score |
|---|---|
| Accuracy | **0.949** |
| Precision | 0.946 |
| Recall | 0.921 |
| F1 Score | 0.933 |

## 📂 Project Structure

```
.
├── Makefile              # Dependency-driven pipeline orchestration
├── scripts/              # One script per pipeline stage
│   ├── download_data.py
│   ├── preprocess.py
│   ├── features.py
│   ├── train.py
│   ├── predict.py
│   └── evaluate.py
├── data/raw/             # Source data
├── data/processed/       # Cleaned data (generated)
├── features/             # Engineered features (generated)
├── models/               # Trained model (generated)
├── results/              # Predictions & metrics (generated)
└── requirements.txt
```

## 🛠 Tech Stack

`Python 3` · `pandas` · `scikit-learn` (RandomForestClassifier) · `matplotlib` · `GNU Make`

---

<div align="center">
<sub>Built by <a href="https://github.com/zohairmaken">Zohair Maken</a></sub>
</div>
