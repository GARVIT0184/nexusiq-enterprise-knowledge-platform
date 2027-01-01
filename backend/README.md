# NexusIQ Backend

## Requirements

- Python 3.11 or newer
- pip

## Local setup (PowerShell)

```powershell
cd backend
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

If PowerShell blocks activation, use the environment interpreter directly:

```powershell
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
```

## Run the API

From the `backend` directory:

```powershell
python -m uvicorn app.main:app --reload
```

Open:
- API root: http://127.0.0.1:8000/
- Health: http://127.0.0.1:8000/api/v1/health
- Interactive API docs: http://127.0.0.1:8000/docs

## Quality checks

```powershell
ruff check .
ruff format --check .
pytest
```

## Current scope

This is the initial API foundation only. It does not yet implement document ingestion, database persistence, authentication, embeddings, or RAG.
