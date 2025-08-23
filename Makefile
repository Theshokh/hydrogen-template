.PHONY: install run test init-db

VENV?=.venv
PY?=$(VENV)/bin/python
PIP?=$(VENV)/bin/pip
PYTEST?=$(VENV)/bin/pytest

$(VENV):
	python3 -m venv $(VENV)
	$(PIP) install --upgrade pip

install: $(VENV)
	$(PIP) install -r requirements.txt

run:
	$(PY) wsgi.py

init-db:
	FLASK_APP=wsgi:app $(PY) -m flask init-db

test: install
	$(PYTEST) -q