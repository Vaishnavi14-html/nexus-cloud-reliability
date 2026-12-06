install:
	python -m pip install -r requirements.txt

run:
	uvicorn nexus.api:app --app-dir src --reload

test:
	python -m pytest

sample:
	PYTHONPATH=src python scripts/analyze_costs.py data/sample_costs.csv --budget 500
