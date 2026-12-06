# Runbook: local development

## Start the API

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
uvicorn nexus.api:app --app-dir src --reload
```

Open http://127.0.0.1:8000/docs for interactive API documentation.

## Run tests

```bash
python -m pytest
```

## Docker

```bash
docker compose up --build
```

Stop with `docker compose down`. This project does not provision AWS resources.
