PYTHON := venv/bin/python

.PHONY: install_requirements run test

venv/bin/python:
	python3 -m venv venv

install_requirements: venv/bin/python
	$(PYTHON) -m pip install -r requirements.txt

run: venv/bin/python
	$(PYTHON) server.py

test: venv/bin/python
	$(PYTHON) -m pytest -v
