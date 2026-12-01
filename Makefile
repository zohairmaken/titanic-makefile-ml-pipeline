# ============================================================
# Titanic ML Pipeline — Makefile Automation
# Author: Zohair Maken
# ============================================================

PYTHON = python

RAW_DATA      = data/raw/titanic.csv
PROCESSED_DATA = data/processed/processed.csv
FEATURE_DATA  = features/features.csv
MODEL         = models/model.pkl
PREDICTIONS   = results/predictions.csv
METRICS       = results/metrics.txt

.PHONY: all setup clean

all: $(METRICS)

setup:
	$(PYTHON) -m pip install -r requirements.txt

$(RAW_DATA):
	$(PYTHON) scripts/download_data.py

$(PROCESSED_DATA): $(RAW_DATA)
	$(PYTHON) scripts/preprocess.py

$(FEATURE_DATA): $(PROCESSED_DATA)
	$(PYTHON) scripts/features.py

$(MODEL): $(FEATURE_DATA)
	$(PYTHON) scripts/train.py

$(PREDICTIONS): $(MODEL)
	$(PYTHON) scripts/predict.py

$(METRICS): $(PREDICTIONS)
	$(PYTHON) scripts/evaluate.py

clean:
	rm -rf data/processed/*
	rm -rf features/*
	rm -rf models/*
	rm -rf results/*
	@echo "Pipeline artifacts cleaned."
