# FastAPI Starter

A minimal FastAPI application with templates, static files, and tests.

## Quick start

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Run tests

```bash
pytest -q
```

## Project layout

```
app/
  main.py
  api/
    __init__.py
    routes.py
  core/
    __init__.py
    config.py
  templates/
    base.html
    index.html
  static/
    css/style.css
    js/app.js
tests/
  test_app.py
```
