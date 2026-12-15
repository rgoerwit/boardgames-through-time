# Board Games Through Time

A 48 × 32 inch poster tracing how board and card game designs evolved from the early commercial era through November 2026. Follow a favorite game backward to see which ideas it borrowed, which designs it reworked, and which games make useful comparisons in play.

[Print PDF](poster/board-games-through-time.pdf) · [SVG](poster/board-games-through-time.svg) · [Preview](poster/preview.png)

ChatGPT-6.2 Sol Medium effort was used for most of the work. The project keeps its editorial decisions, evidence and drawing instructions in readable files so a human or a different AI can review and reproduce it.

## Build the poster

On macOS, clone the repo and run `make`. The stock Apple Command Line Tools provide Git, Make and Python on supported Macs. The first build creates `.venv/` and installs the dependencies from `requirements.txt`. Later builds reuse the environment and reinstall dependencies when that file changes.

```sh
git clone https://github.com/rgoerwit/boardgames-through-time.git
cd boardgames-through-time
make
```

The build writes the verified 48 × 32 inch PDF, SVG, preview and TSV exports to `build/`. Print the PDF at actual size. Run `make release` when you want to refresh the checked-in artwork and reference tables.

The build needs Python 3.9 or newer with `venv` and internet access for the first dependency install. If a Mac is missing Apple's command-line tools, install them with `xcode-select --install`. Use `make BOOTSTRAP_PYTHON=/path/to/python3` on a fresh checkout to select a newer interpreter. Use `make PYTHON=/path/to/venv/bin/python` to use an existing environment with the repo's dependencies installed.

The exact layout uses Arial, Arial Bold, Arial Narrow Bold and Georgia. The generator defaults to the macOS supplemental font folder. For a different installation, set `POSTER_FONT_DIR` to a folder containing `Arial.ttf`, `Arial Bold.ttf`, `Arial Narrow Bold.ttf` and `Georgia.ttf` from a licensed installation. The checked-in PDF is available for printing on a machine without those fonts.

## Set up Codex for this checkout

Codex is optional for the build. If you want to edit or review the chart with Codex, install the [ChatGPT desktop app](https://chatgpt.com/download/), sign in, and choose Codex. Open the cloned folder as a local project and reuse that sidebar project for future chats. The checkout already includes `AGENTS.md`, so you can start with the project's instructions and sources in place. [OpenAI's guide to projects and chats](https://learn.chatgpt.com/docs/projects)

If the Codex CLI is on your PATH, `make codex` opens the current checkout on macOS by passing its canonical folder path to `codex app`. The target can be rerun and does not provision any named project. If the app asks you to add the folder, do that once, then select the existing project for that folder. From the CLI, running `codex` in the checkout already uses it as the working project. [Codex CLI command reference](https://learn.chatgpt.com/docs/developer-commands?surface=cli#codex-app)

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
