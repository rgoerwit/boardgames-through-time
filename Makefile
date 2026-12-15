.DEFAULT_GOAL := poster

BOOTSTRAP_PYTHON ?= python3
CODEX ?= codex

.PHONY: help poster check release codex

# Use a project-local environment unless the caller provides an interpreter.
ifndef PYTHON
PYTHON := .venv/bin/python
POSTER_DEPS := .venv/.requirements-installed

.venv/bin/python:
	@"$(BOOTSTRAP_PYTHON)" -c 'import sys; sys.exit("The poster requires Python 3.9 or newer." if sys.version_info < (3, 9) else 0)'
	"$(BOOTSTRAP_PYTHON)" -m venv .venv

.venv/.requirements-installed: requirements.txt .venv/bin/python
	"$(PYTHON)" -m pip install --disable-pip-version-check -r requirements.txt
	touch "$@"
endif

help:
	@printf '%s\n' 'make           Build and verify the poster in build/' \
	               'make check     Verify committed tables and print files without fonts' \
	               'make release   Refresh the checked-in poster and reference TSVs' \
	               'make codex     Open this checkout in the macOS Codex app'

poster: $(POSTER_DEPS)
	"$(PYTHON)" src/poster.py
	"$(PYTHON)" scripts/export_tables.py

check: $(POSTER_DEPS)
	"$(PYTHON)" scripts/check_poster.py

release: poster
	cp build/board-games-through-time.pdf build/board-games-through-time.svg poster/
	cp build/preview.png poster/
	mkdir -p data/reference
	cp build/tables/*.tsv data/reference/

codex:
	"$(CODEX)" app "$$(pwd -P)"
