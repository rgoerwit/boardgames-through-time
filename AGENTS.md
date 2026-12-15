# Board Games Through Time

Start with [README.md](README.md). Use the repo-local [build-poster skill](.agents/skills/build-poster/SKILL.md) for a print, preview or release build. For a straightforward copy of the current poster, run `make` from the checkout and deliver `build/board-games-through-time.pdf`. Use `make release` when updating the checked-in artwork and reference tables.

## Edit the chart

Read [the reconstruction guide](docs/reconstruction.md) for the layout, chronology and evidence rules. Use [the data dictionary](docs/data-dictionary.md) to find the source tables. Work from stable game IDs. Make changes in the editable TSVs or generator and regenerate the published outputs.

Adopt the perspective of a skilled tabletop gamer. Compare concrete decisions, costs, available information and incentives. Distinguish documented ancestry, a title or shared setting, and a rules parallel. Check original rules, credits and designer accounts where available. Favor the most informative links that can be traced at print size. Keep dates, lane assignments and legend marks consistent across the artwork and registers.

## Submit changes

Work on a feature branch and use a pull request to change protected `main`. Follow [CONTRIBUTING.md](CONTRIBUTING.md) and summarize sources and print checks in the pull request. Keep temporary proofs, private notes and source photos outside tracked files. Use Markdown and TSV for documentation and data, and PDF, SVG and PNG for poster exports.
