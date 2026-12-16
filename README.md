# Board Games Through Time

Pick a board game you know and follow the arrows backward. This 48 × 32 inch poster traces how familiar games borrowed ideas, how later editions changed them, and where games use similar rules. It covers tabletop board games through November 2026. Card games and video games appear when they help explain how a board game developed.

- **See or print it.** Open the current poster or download a published edition. [Current poster PDF](poster/board-games-through-time.pdf) · [Image preview](poster/preview.png) · [Print an existing edition](#print-an-existing-edition)
- **Make a copy from the project files.** The Mac quick start walks you through building a PDF, with or without Codex. [Mac quick start](#mac-quick-start)
- **Suggest a correction or try an edit.** Tell us what you spotted or make a private copy and try the change yourself. [Update or extend the poster](#update-or-extend-the-poster)

ChatGPT-6.2 Sol Medium effort was used for most of the work. The project includes the game lists, evidence, and instructions used to draw the poster, so readers can check the research or make their own copy.

## Print an existing edition

Download the print PDF and choose **Actual Size** or **100%** when ordering or printing at 48 × 32 inches. Look under the title for the edition tag and at the bottom for the link to its original PDF. Print revision 9 has the tag `print-2026-12-16-r4` on the poster and the source ZIP. Its build shows both the working-proof code and the base print tag after a chart edit. [Download the print PDF](https://github.com/rgoerwit/boardgames-through-time/releases/download/print-2026-12-16-r4/board-games-through-time.pdf) · [All print releases](https://github.com/rgoerwit/boardgames-through-time/releases)

## Mac quick start

Building the poster means using the project files to make a new PDF. Choose the ZIP download to build the published edition. Choose Git if you want the latest project files or plan to edit and share changes. Either way, you can ask Codex to run the build for you. [Set up Codex](#set-up-codex-for-this-checkout)

First, give your Mac the tools it needs. Open **Terminal** from **Applications → Utilities**, or search for it in Spotlight. Enter the command below. If macOS offers to install the Command Line Tools, click **Install** and wait for it to finish. If Terminal says the tools are already installed, continue below.

```sh
xcode-select --install
```

### Build from the source ZIP

1. Open the print release page. Under **Assets**, choose **Source code (zip)**. This downloads a compressed copy of the files used for that edition. Find it in **Downloads** in Finder and double-click it if your Mac hasn’t already opened it. The resulting folder contains this README and a file named `Makefile`. [Latest print release](https://github.com/rgoerwit/boardgames-through-time/releases/tag/print-2026-12-16-r4)
2. In Terminal, type `cd` and a space, then drag the folder from Finder into the Terminal window. Press **Return**. This tells Terminal which folder to work in.
3. Enter the commands below one at a time. The first makes the poster. The second opens it in your PDF viewer. On the first run, `make` downloads the Python tools this project needs and can take a few minutes.

```sh
make
open build/board-games-through-time.pdf
```

If Codex finishes the build but can’t open your PDF viewer, open the extracted project folder in Finder, open `build`, and double-click `board-games-through-time.pdf`. If that still doesn’t open the file, start Preview and choose **File → Open**, then select the PDF in `build`. The copy in `poster` is the original print edition.

You can also try a private edit in the extracted folder. Ask Codex to change a label and rebuild the PDF in that folder. The rebuilt PDF shows a working-proof code and a “Based on” tag under the title. Copy that whole line if you report a problem.

These ZIP steps work without Git commands or a GitHub account. To get the newest build tools, download the current project ZIP and follow the same steps. [Current project ZIP](https://github.com/rgoerwit/boardgames-through-time/archive/refs/heads/main.zip)

### Build from a Git copy

Git keeps track of changes to files. GitHub holds this project’s shared copy, called a **repository**. To **clone** the repository is to download the files and their change history into a new folder on your Mac. Anyone can clone this public project.

If you already have a `boardgames-through-time` folder, you can open that copy in Codex or Terminal. For a first clone, enter these commands one at a time. They download the project into a new folder inside Documents and tell Terminal to work there.

```sh
cd ~/Documents
git clone https://github.com/rgoerwit/boardgames-through-time.git
cd boardgames-through-time
```

Now you can open the project folder in Codex or run the build yourself in Terminal.

```sh
make
open build/board-games-through-time.pdf
```

## Set up Codex for this checkout

1. Use the ZIP download to build a published edition or try a private edit. Follow the Git steps if you plan to share your edits with the project. [Build from a Git copy](#build-from-a-git-copy) · [Build from the source ZIP](#build-from-the-source-zip)
2. Install the ChatGPT desktop app, sign in, and choose **Codex**. Open the folder that contains this README as a local project. Choose the same project in Codex next time you want to work on the poster. [Download the ChatGPT desktop app](https://chatgpt.com/download/)
3. Try asking, “Build the poster, help me install anything missing, and show me where to open the PDF.” Codex reads the project’s instructions and runs the build in that folder. It may ask you to approve the Apple tools installation or let it download Python packages on the first build.

If you already use Codex from Terminal, run `codex` in the project folder. You can also run `make codex` there to open that folder in the Mac app. [Codex CLI command reference](https://learn.chatgpt.com/docs/developer-commands?surface=cli#codex-app)

## Update or extend the poster

- **Tell us what you spotted.** A GitHub issue is a note the project can track and discuss. Copy the version line under the title so others can identify the same chart. If it says “Working proof,” include the code and the “Based on” tag if shown. Sign in to GitHub, open an issue, and tell us which game, label, or arrow you mean. A page number in a rulebook, a designer interview, or an example of how a turn works can help us check it. [Open a poster correction issue](https://github.com/rgoerwit/boardgames-through-time/issues/new/choose)
- **Try an edit on your Mac.** For a private edit, [use the extracted source ZIP](#build-from-the-source-zip) and rebuild the PDF in the same folder. You can do this without Git. If you plan to share your edit, clone the project and open the folder in Codex. For example, ask “Check this label against the publisher’s rules, update it on a new branch, and open the new PDF. Keep the changes on my Mac.” A **branch** gives the edit its own line of work so you can keep it separate from the shared version. You can build a private copy and stop there. [Edit and view the poster locally](CONTRIBUTING.md#edit-and-view-the-poster-locally)
- **Offer your edit to the project.** A **pull request** is a proposal on GitHub that shows the changes and lets the project’s maintainers review and accept them. GitHub requires an approving review before a change can be merged. The contributing guide explains who can approve and what to do if a check is waiting. [Share a change on GitHub](CONTRIBUTING.md#share-a-change-on-github)

## Review the poster in a standalone AI chat

You can get a second opinion about the poster in an ordinary ChatGPT chat or another AI assistant. This is useful if you want to ask about a label, a missing game, or a connection and the chat cannot see your project folder. You can start with the files on GitHub.

1. Download the PDF and attach it to the chat, or share the link if the assistant can open it. Point to the part you want it to look at. For example, ask “Does this arrow mean the designer borrowed a rule? Can you find a source that supports it?” [Current poster PDF](poster/board-games-through-time.pdf)
2. If the question needs more context, share the list of games for edition names, the list of connections for sources, or the guide that explains how the poster was researched and laid out. Ask the assistant to show its sources and say when the evidence only shows that two games play alike. [Game list](data/reference/game-roster.tsv) · [Connections and sources](data/reference/relationships.tsv) · [How the poster was put together](docs/reconstruction.md)

To put a suggestion into the poster and build a new PDF, use the project folder in Codex or report the suggestion to the project. [Ways to contribute](#update-or-extend-the-poster)

## Repository map

A GitHub repository is the project’s files and the record of changes to them. Like a folder on your Mac, it contains smaller folders. The three to know here are `poster/`, `data/`, and `src/`.

- **`poster/` has the finished artwork.** Open the PDF to see or print the current version.
- **`data/` has the editable lists.** For example, one table lists games and editions, and another records what connects them and where the evidence comes from. Most of these files end in `.tsv`. Each line is a row and tabs separate the columns. You can read them on GitHub or open them in a spreadsheet app.
- **`src/` has the drawing code.** When you run `make`, the code reads those lists and draws the timeline, arrows, legend, and close-ups. It saves a new PDF and other files in `build/` on your computer. The editable lists and code together are the poster’s source files.

| File or directory | Purpose |
| --- | --- |
| [docs/architecture.md](docs/architecture.md) | Recent-first selection principles, relationship priorities and a source-to-output map for common edits. |
| [docs/reconstruction.md](docs/reconstruction.md) | Editorial persona, taxonomy, time weighting, relationship rules, worked examples and proof checks. |
| [docs/data-dictionary.md](docs/data-dictionary.md) | Inventory and field definitions for the TSV inputs and exports. |
| [data/](data/) | Lists of games, connections, placements, evidence, and recorded play counts. |
| [data/reference/](data/reference/) | Tables the build produces for browsing the full game list, connections, and what is drawn on the poster. |
| [src/poster.py](src/poster.py) | Draws the same poster as PDF and SVG, including boxes, routes, legend and links. |
| [src/genre_panels.py](src/genre_panels.py) | Defines the nine close-up panels and their stories. |
| [src/lineage_audit.py](src/lineage_audit.py) | Resolves play families and input order, checks route placement and audits relationship types against the artwork. |
| [scripts/](scripts/) | Exports and verifies the reference tables and print files. |
| [poster/](poster/) | The current one-page PDF, a zoomable SVG, and an image preview. |
| [Makefile](Makefile), [requirements.txt](requirements.txt) | Build targets and Python dependencies. |
| [CHANGELOG.md](CHANGELOG.md) | Brief notes for each tagged print release. |
| [AGENTS.md](AGENTS.md), [CONTRIBUTING.md](CONTRIBUTING.md) | Working instructions for AI assistants and contributors. |
| [.agents/skills/](.agents/skills/) | Separate Codex skills for rebuilding the current poster and for updating its content. |
| [.github/](.github/) | Issue and pull request templates and automated checks. |
| [LICENSE](LICENSE), [LICENSES/](LICENSES/) | MIT for code and CC BY 4.0 for original poster and content, with attribution and scope. |
| [.gitignore](.gitignore), [scratch/](scratch/) | Exclusions and a local area for proofs and notes. Git tracks only the placeholder in `scratch/`. |

## Build details

Use this section if you need to set up a different Python installation, build without internet access, or check that a rebuild matches a particular print edition.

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
git clone --branch print-2026-12-16-r4 --single-branch \
  https://github.com/rgoerwit/boardgames-through-time.git boardgames-through-time-print
cd boardgames-through-time-print
make
make check
cmp build/board-games-through-time.pdf poster/board-games-through-time.pdf
```
