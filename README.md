# Board Games Through Time

A curated 48 × 32 inch map of tabletop board-game design through November 2026. Standalone card games and video games appear where they help explain a significant board-game lineage. It starts from games current players recognize and traces the earlier designs that explain them. Follow a favorite game backward to see which ideas it borrowed, which designs it reworked, and which games make useful comparisons in play.

[Latest print release](https://github.com/rgoerwit/boardgames-through-time/releases/tag/print-2026-12-15-r5) · [Current PDF](poster/board-games-through-time.pdf) · [SVG](poster/board-games-through-time.svg) · [Preview](poster/preview.png)

ChatGPT-6.2 Sol Medium effort was used for most of the work. The project keeps its editorial decisions, evidence and drawing instructions in readable files so a human or a different AI can review and reproduce it.

## Print an existing edition

Print the latest edition at actual size on 48 × 32 inch stock. For future editions, look in the footer for the print tag and the direct link to the original PDF. It includes Moon Colony Bloodbath in the Cards & combinations close-up. [Download the print PDF](https://github.com/rgoerwit/boardgames-through-time/releases/download/print-2026-12-15-r5/board-games-through-time.pdf) · [All print releases](https://github.com/rgoerwit/boardgames-through-time/releases)

## Mac quick start

1. **Get the build tools.** Open Terminal. If the tools are missing, run `xcode-select --install`, click **Install** when macOS prompts you, and wait for setup to finish. Apple’s Command Line Tools provide Git, Make, and Python on current Macs.
2. **Choose how to get the source files.** For a one-time build, use the ZIP steps below. To get a copy you can update or contribute to, follow the Git steps.

### Build from the source ZIP

1. On the [latest print release](https://github.com/rgoerwit/boardgames-through-time/releases/tag/print-2026-12-15-r5), look under **Assets** and click **Source code (zip)**. In Finder, open Downloads and double-click the ZIP if your Mac hasn't already unpacked it. The extracted folder has a name like `boardgames-through-time-print-2026-12-15-r5` and contains `README.md` and `Makefile`.
2. In Terminal, type `cd` followed by a space, drag the extracted folder from Finder into the Terminal window, and press Return. This tells Terminal to work in that folder.
3. Run these commands one at a time. The first builds the poster and the second opens it in your PDF viewer.

```sh
make
open build/board-games-through-time.pdf
```

The first build downloads its Python packages and can take a few minutes. You can also open `build/board-games-through-time.pdf` in Finder. This ZIP workflow uses the Mac build tools and works without Git commands or a GitHub account.

### Build from a Git copy

1. **Download a working copy.** A repository is the project’s collection of source files and change history. Cloning it makes a copy of both on your Mac. The first command below puts the copy in a folder named `boardgames-through-time`. The second command tells Terminal to work in that folder.
2. **Build the poster.** The third command builds from that folder. `make` runs the project’s build instructions, installs the Python packages it needs on the first run, and writes the PDF.

```sh
git clone https://github.com/rgoerwit/boardgames-through-time.git
cd boardgames-through-time
make
```

Open the `build` folder in Finder and double-click `board-games-through-time.pdf`. From Terminal, `open build/board-games-through-time.pdf` does the same thing. Print at actual size on 48 × 32 inch stock.

**Using Codex?** Open the extracted or cloned folder in Codex and ask, “Build the poster, help me install anything missing, and show me where to open the PDF.” Codex may ask you to approve Apple’s installer or allow the first download of Python packages. A GitHub account is only needed when you want to contribute through GitHub. [Set up Codex for this checkout](#set-up-codex-for-this-checkout)

## Build details

The first run creates `.venv/`, a private Python setup inside this project folder, and installs the dependencies from `requirements.txt` there. Later runs reuse the environment and reinstall dependencies when that file changes. Run `make release` to refresh the artwork and tables checked into the repo. Run `make check` to verify structure and links in the checked-in TSVs, PDF and SVG without the print fonts.

The build needs Python 3.9 or newer with `venv`. The first dependency install needs access to the Python package index or a local package cache. If Codex's sandbox blocks that install, grant network access for the build when prompted or run `make` in Terminal from the same checkout. Subsequent builds use the dependencies already in `.venv/`. Use `make BOOTSTRAP_PYTHON=/path/to/python3` on a fresh checkout to select a newer interpreter. Use `make PYTHON=/path/to/venv/bin/python` to use an existing environment with the repo's dependencies installed.

The exact layout uses Arial, Arial Bold, Arial Narrow Bold and Georgia. The generator defaults to the macOS supplemental font folder. For a different installation, set `POSTER_FONT_DIR` to a folder containing `Arial.ttf`, `Arial Bold.ttf`, `Arial Narrow Bold.ttf` and `Georgia.ttf` from a licensed installation. The checked-in PDF is available for printing on a machine without those fonts.

### Build with an offline dependency cache

On a connected machine with the same OS, CPU architecture and Python minor version, download the packages for this checkout:

```sh
python3 -m venv .venv
.venv/bin/python -m pip download -r requirements.txt -d /path/to/wheelhouse
```

Copy that directory to the build machine and run from the checkout:

```sh
PIP_NO_INDEX=1 PIP_FIND_LINKS=/path/to/wheelhouse make
```

### Rebuild an exact print release

Use a separate clone at the release tag, run the source build, and compare with the PDF committed at the tag. `cmp` exits successfully and prints nothing when the files match.

```sh
git clone --branch print-2026-12-15-r5 --single-branch \
  https://github.com/rgoerwit/boardgames-through-time.git boardgames-through-time-print
cd boardgames-through-time-print
make
make check
cmp build/board-games-through-time.pdf poster/board-games-through-time.pdf
```

## Set up Codex for this checkout

Codex is optional for the build. If you want to edit or review the chart with Codex, install the [ChatGPT desktop app](https://chatgpt.com/download/), sign in, and choose Codex. Open the cloned folder as a local project and reuse that sidebar project for future chats. Codex can discover `AGENTS.md` and the repo-local `build-poster` and `update-poster` skills from the checkout. To invoke the skill directly, ask Codex to use `$build-poster`. [OpenAI's guide to projects and chats](https://learn.chatgpt.com/docs/projects)

If the Codex CLI is on your PATH, `make codex` opens the current checkout on macOS by passing its canonical folder path to `codex app`. The target can be rerun and does not provision any named project. If the app asks you to add the folder, do that once, then select the existing project for that folder. From the CLI, running `codex` in the checkout already uses it as the working project. [Codex CLI command reference](https://learn.chatgpt.com/docs/developer-commands?surface=cli#codex-app)

## Update or extend the poster

Use a working clone of the latest `main`. If you have repository write access, branch from `main` in your clone. If you are contributing from outside the project, fork the repo, start from the fork's current `main`, and open your pull request against this repository's `main`. Set a Git author name and email before committing if you haven't done so. GitHub's account settings provide a no-reply address if you prefer to keep your email private. [GitHub guide to forking](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks/fork-a-repo) · [Setting your commit email](https://docs.github.com/en/account-and-profile/how-tos/email-preferences/setting-your-commit-email-address)

```sh
git switch main
git pull --ff-only
git switch -c feature/short-description
```

Read [AGENTS.md](AGENTS.md) and [the architecture guide](docs/architecture.md). If using Codex, ask it to use `$update-poster`. Edit the source data or generator. Run `make release` to refresh the checked-in poster and reference tables, then run `make check` and inspect the changed area of the PDF at actual size. For a private copy, open `build/board-games-through-time.pdf` and keep your work on your local feature branch. To propose the change for the shared poster, commit the relevant source and generated files, push your feature branch, and open a pull request. [Contribution guide](CONTRIBUTING.md)

GitHub requires a pull request for everyone, passing poster-file and Git-history secret checks, an up-to-date branch, and resolution of open review conversations before a squash or rebase merge. A separate approving review is optional. GitHub can ask a maintainer to approve the first Actions run from a fork contributor.

## Repository map

| File or directory | Purpose |
| --- | --- |
| [docs/architecture.md](docs/architecture.md) | Recent-first selection principles, relationship priorities and a source-to-output map for common edits. |
| [docs/reconstruction.md](docs/reconstruction.md) | Editorial persona, taxonomy, time weighting, relationship rules, worked examples and proof checks. |
| [docs/data-dictionary.md](docs/data-dictionary.md) | Inventory and field definitions for the TSV inputs and exports. |
| [data/](data/) | Editable source tables for games, relationships, placement, evidence and the play snapshot. |
| [data/reference/](data/reference/) | Generated roster, ranked predecessors, one-row-per-game lineage table, merged relationship register and poster manifests. |
| [src/poster.py](src/poster.py) | Draws the same poster as PDF and SVG, including boxes, routes, legend and links. |
| [src/genre_panels.py](src/genre_panels.py) | Defines the nine close-up panels and their stories. |
| [src/lineage_audit.py](src/lineage_audit.py) | Resolves play families and input order, checks route placement and audits relationship types against the artwork. |
| [scripts/](scripts/) | Exports and verifies the reference tables and print files. |
| [poster/](poster/) | Published one-page PDF, SVG and PNG preview. |
| [Makefile](Makefile), [requirements.txt](requirements.txt) | Build targets and Python dependencies. |
| [CHANGELOG.md](CHANGELOG.md) | Brief notes for each tagged print release. |
| [AGENTS.md](AGENTS.md), [CONTRIBUTING.md](CONTRIBUTING.md) | Working instructions for AI assistants and contributors. |
| [.agents/skills/](.agents/skills/) | Separate Codex skills for rebuilding the current poster and for updating its content. |
| [.github/](.github/) | Issue and pull request templates and automated checks. |
| [LICENSE](LICENSE), [LICENSES/](LICENSES/) | MIT for code and CC BY 4.0 for original poster and content, with attribution and scope. |
| [.gitignore](.gitignore), [scratch/](scratch/) | Exclusions and a local area for proofs and notes. Git tracks only the placeholder in `scratch/`. |

## Start a new AI conversation

Give the assistant this README, `AGENTS.md`, the reconstruction guide, the PDF or SVG, and the TSVs in `data/reference/`. For changes, give it the checkout and ask it to reason like an experienced player who can explain a turn in both games. Ask it to cite evidence, distinguish lineage from similarity and proof any new lines against the printed legend. The exact build comes from the source and input tables in this repo.

Open a [poster correction issue](https://github.com/rgoerwit/boardgames-through-time/issues/new/choose) if you spot a missing game, a questionable relationship or a label that needs work. See [CONTRIBUTING.md](CONTRIBUTING.md) for the feature branch and pull request workflow.
