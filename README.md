# Calculator API

A small FastAPI service with addition, subtraction, multiplication, and division endpoints.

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

## Multiply two numbers

Send a `POST` request to `/multiply`:

```json
{
  "a": 6,
  "b": 7
}
```

Response:

```json
{
  "result": 42
}
```

## Divide two numbers

Send a `POST` request to `/divide`:

```json
{
  "a": 10,
  "b": 2
}
```

Response:

```json
{
  "result": 5
}
```

The API returns `400 Bad Request` if `b` is zero.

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
    division.py     # Division logic
    multiplication.py  # Multiplication logic
    subtraction.py     # Subtraction logic
  main.py           # FastAPI application
tests/
  test_division.py  # Division API tests
  test_multiplication.py  # Multiplication API tests
requirements.txt
requirements-dev.txt
```
