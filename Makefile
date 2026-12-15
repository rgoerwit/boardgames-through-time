PYTHON ?= python3

.PHONY: poster release

poster:
	$(PYTHON) src/poster.py
	$(PYTHON) scripts/export_tables.py

release: poster
	cp build/board-games-through-time.pdf build/board-games-through-time.svg poster/
	cp build/preview.png poster/
	mkdir -p data/reference
	cp build/tables/*.tsv data/reference/
