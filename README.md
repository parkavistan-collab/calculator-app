# Calculator API

A small FastAPI service with addition and subtraction endpoints.

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Run

```powershell
python -m uvicorn app.main:app --reload
```

The API is available at `http://127.0.0.1:8000`. Interactive API documentation is at `http://127.0.0.1:8000/docs`.

## Add two numbers

Send a `POST` request to `/add`:

```json
{
  "a": 5,
  "b": 3
}
```

Response:

```json
{
  "result": 8
}
```

## Subtract two numbers

Send a `POST` request to `/subtract`:

```json
{
  "a": 10,
  "b": 3
}
```

Response:

```json
{
  "result": 7
}
```

## Run tests

```powershell
python -m pip install -r requirements-dev.txt
python -m unittest discover -s tests
```

## Project structure

```text
app/
  api/
    routes.py       # HTTP endpoint and request/response models
  services/
    addition.py     # Addition logic
    subtraction.py  # Subtraction logic
  main.py           # FastAPI application
tests/
  test_subtraction.py  # Subtraction API tests
requirements.txt
requirements-dev.txt
```
