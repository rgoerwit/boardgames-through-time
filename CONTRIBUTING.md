# Contributing

Game corrections, source improvements and readable routes are welcome. A useful proposal identifies the editions involved, names the specific game decision or subsystem at issue and provides a link to the strongest available evidence.

## Work on a feature branch

GitHub requires a pull request into `main`, including for maintainers. Use squash or rebase when merging. Resolve any open review conversations first.

```sh
git switch main
git pull --ff-only
git switch -c feature/short-description
```

Update the relevant editable TSVs or generator, rebuild with `make release`, and review the resulting diff. Run `make check` and commit the changed inputs and corresponding reference tables and print artwork together. GitHub checks the committed data, PDF and SVG structure and scans Git history for secrets. Use a local Mac build and print proof to verify visual changes. Push the feature branch and open a pull request against `main`. For a proposed link, explain its relationship type, what players will recognize and where it belongs on the map or in a close-up.

## Editorial and print review

- Use a named edition and preserve stable game IDs. Check a rulebook, designer statement or publisher source before upgrading a comparison to a directional link.
- Route the strongest links first. Use matching letters where a long line crosses crowded lanes. Check arrowheads, legend samples, secondary lanes and close-up tabs after every layout change.
- Open the 48 × 32 inch PDF. Inspect the changed region and its legend at actual size. Confirm that the first ranked inputs and displayed routes agree with the generated tables.
- Keep private notes, source photos, local credentials, tokens and exploratory exports in local storage. Git ignores `scratch/` and `build/`. Review the staged files and run a secret scan before pushing.

See the [reconstruction guide](docs/reconstruction.md) and [data dictionary](docs/data-dictionary.md) for the underlying decisions and table formats.

## Print releases

Tag the reviewed commit on `main` as `print-YYYY-MM-DD` when publishing a print edition. Build from that commit with the specified fonts, verify the one-page 48 × 32 inch PDF and attach the exact verified PDF to the GitHub release. Use the notes to identify the chart's evidence coverage, summarize changes since the last edition and give reuse credit under the [license scope](LICENSES/README.md).

Contribute material you have the right to share under the license for the files you change. Keep publisher artwork and other externally licensed material out of the submission unless its terms permit inclusion.
