# Board Games Through Time

A 48 × 32 inch poster tracing how board and card game designs evolved from the early commercial era through November 2026. Follow a favorite game backward to see which ideas it borrowed, which designs it reworked, and which games make useful comparisons in play.

[Print PDF](poster/board-games-through-time.pdf) · [SVG](poster/board-games-through-time.svg) · [Preview](poster/preview.png)

ChatGPT-6.2 Sol Medium effort was used for most of the work. The project keeps its editorial decisions, evidence and drawing instructions in readable files so a human or a different AI can review and reproduce it.

## Build the poster

Use Python 3.10 or newer and GNU Make. The exact layout uses Arial, Arial Bold, Arial Narrow Bold and Georgia. The generator defaults to the macOS supplemental font folder. On other systems, point `POSTER_FONT_DIR` to a folder from a licensed font installation containing `Arial.ttf`, `Arial Bold.ttf`, `Arial Narrow Bold.ttf` and `Georgia.ttf`. If the fonts are unavailable, use the checked-in PDF for printing.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
make poster PYTHON=.venv/bin/python
```

The command writes the PDF, SVG, preview and TSV exports to `build/` and checks the drawing against the relationship data. Without Make, run `.venv/bin/python src/poster.py` followed by `.venv/bin/python scripts/export_tables.py`. Use `make release PYTHON=.venv/bin/python` to refresh the checked-in outputs after review. Print the PDF at actual size on 48 × 32 inch stock.

## Repository map

| File or directory | Purpose |
| --- | --- |
| [docs/reconstruction.md](docs/reconstruction.md) | Editorial persona, taxonomy, time weighting, relationship rules, worked examples and proof checks. |
| [docs/data-dictionary.md](docs/data-dictionary.md) | Inventory and field definitions for the TSV inputs and exports. |
| [data/](data/) | Editable source tables for games, relationships, placement, evidence and the play snapshot. |
| [data/reference/](data/reference/) | Generated roster, ranked predecessors, one-row-per-game lineage table, merged relationship register and poster manifests. |
| [src/poster.py](src/poster.py) | Draws the same poster as PDF and SVG, including boxes, routes, legend and links. |
| [src/genre_panels.py](src/genre_panels.py) | Defines the nine close-up panels and their stories. |
| [src/lineage_audit.py](src/lineage_audit.py) | Resolves play families and input order, checks route placement and audits relationship types against the artwork. |
| [scripts/export_tables.py](scripts/export_tables.py) | Builds the reference tables, checks PDF and SVG dimensions and renders the preview. |
| [poster/](poster/) | Published one-page PDF, SVG and PNG preview. |
| [Makefile](Makefile), [requirements.txt](requirements.txt) | Build targets and Python dependencies. |
| [AGENTS.md](AGENTS.md), [CONTRIBUTING.md](CONTRIBUTING.md) | Working instructions for AI assistants and contributors. |
| [.gitignore](.gitignore), [scratch/](scratch/) | Exclusions and a local area for proofs and notes. Git tracks only the placeholder in `scratch/`. |

## Start a new AI conversation

Give the assistant this README, `AGENTS.md`, the reconstruction guide, the PDF or SVG, and the TSVs in `data/reference/`. For changes, give it the checkout and ask it to reason like an experienced player who can explain a turn in both games. Ask it to cite evidence, distinguish lineage from similarity and proof any new lines against the printed legend. The exact build comes from the source and input tables in this repo.

See [CONTRIBUTING.md](CONTRIBUTING.md) for the feature branch and pull request workflow.
