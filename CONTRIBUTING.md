# Contributing

Game corrections, source improvements and readable routes are welcome. A useful proposal identifies the editions involved, names the specific game decision or subsystem at issue and provides a link to the strongest available evidence.

## Edit and view the poster locally

A feature branch is a line of work in your checkout. You can build the PDF and save commits there for your own use. A push copies your commits to GitHub. A pull request (PR) asks a maintainer to incorporate those commits into the shared `main` branch.

Keep using your feature branch if it is for this edit. Starting a new edit from a clean checkout of the project's repository? Create a feature branch from the current `main`:

```sh
git switch main
git pull --ff-only
git switch -c feature/short-description
```

If you cloned a fork, start from the original repository's current `main` and publish through your fork. Check which repository each Git remote points to before pushing. Preserve work in progress when switching branches or updating from `main`. [GitHub guide to working with forks](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks)

Edit the relevant source TSVs or generator, run `make`, and open the generated PDF from the checkout. On a Mac:

```sh
open build/board-games-through-time.pdf
```

You can also open the `build` folder in Finder and double-click the PDF. Use actual size when printing. If you want to save the refreshed poster and reference tables in Git, run `make release` and `make check`. Review and commit the affected source and generated files together. A build for personal use is complete once you verify the local PDF.

## Share a change on GitHub

When you're ready to share, push your feature branch to a repository you can write to. Contributors without write access to this repository push to their own GitHub fork. Open the PR using the feature branch as the source and this repository's `main` as the target. The PR page shows the changed files, checks, and review conversations. For a proposed link, describe its relationship type, the connection players will recognize, and where it belongs on the poster. [GitHub guide to pull requests](https://docs.github.com/en/pull-requests/reference/pull-requests)

GitHub requires a PR even for maintainers. The branch must be up to date with `main`, the poster validation and secret scan must pass, and open review conversations must be resolved. A separate approving review is optional. A maintainer can squash or rebase the PR once it is ready to merge. GitHub automatically deletes merged head branches in this repository. Your local branch stays in your checkout.

| Where work can pause | Who can move it forward |
| --- | --- |
| The first build needs packages and the Codex sandbox blocks internet access. | The user can approve network access for the install or use the Terminal build or offline cache described in the README. |
| Git asks for an author identity or GitHub asks for sign-in. | The user supplies their preferred Git identity or completes sign-in. An account with permission to write to the destination is needed to push. |
| A first-time fork contributor's checks show **Awaiting approval**. | A maintainer with write access inspects the changes and selects **Approve workflows to run** on the PR. This starts CI. [GitHub guide to fork approvals](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/approve-runs-from-forks) |
| A check fails, the branch falls behind, or a review conversation is open. | The contributor or Codex can diagnose failures and update the feature branch. The contributor and reviewer address and resolve review comments. The maintainer merges when the PR is ready. |

## Editorial and print review

- Use a named edition and preserve stable game IDs. Check a rulebook, designer statement or publisher source before upgrading a comparison to a directional link.
- Route the strongest links first. Use matching letters where a long line crosses crowded lanes. Check arrowheads, legend samples, secondary lanes and close-up tabs after every layout change.
- Open the 48 × 32 inch PDF. Inspect the changed region and its legend at actual size. Confirm that the first ranked inputs and displayed routes agree with the generated tables.
- Keep private notes, source photos, local credentials, tokens and exploratory exports in local storage. Git ignores `scratch/` and `build/`. Review the staged files and run a secret scan before pushing.

See the [reconstruction guide](docs/reconstruction.md) and [data dictionary](docs/data-dictionary.md) for the underlying decisions and table formats.

For any game addition, explain which [inclusion criterion](docs/architecture.md#decide-which-games-earn-a-place) it meets. Give the period and evidence of prominence, or name the design gap the game fills. Show why the timeline or a close-up is the right place and what happens to nearby labels and routes.

For a standalone card game or video game proposal, include the edition, the board-game endpoint and a source that traces the design or adaptation. Record the decision in the title-by-title review. [Inclusion criteria](docs/architecture.md#include-standalone-card-games-and-video-games) · [Format review](data/adjacent-format-review.tsv)

## Print releases

In the release PR, add one section to [CHANGELOG.md](CHANGELOG.md) with the exact tag and a link to its GitHub release. Use one to three short bullets for changes readers can see or act on. Combine small related changes and use Git history for routine cleanup, checks and dependency maintenance.

In the same PR, set `PRINT_RELEASE_TAG` in [src/poster.py](src/poster.py) to that exact tag and run `make release`. Check that the footer shows the tag and the full, clickable GitHub PDF download URL for that edition in both print files. When modifying already tagged artwork for unpublished work, clear the tag before regenerating so the proof points readers to the latest published PDF.

After merging, tag the reviewed commit on `main` as `print-YYYY-MM-DD`. For another edition on the same date, use the next revision suffix, such as `-r2`. Build from that commit with the specified fonts and verify the one-page 48 × 32 inch PDF. Publish the GitHub release under the same tag with the exact verified print files. After publishing, check that the URL printed on the poster downloads the released PDF and that its bytes match the verified build. Reuse the changelog bullets in the release notes and include [reuse credit](LICENSES/README.md) there.

Contribute material you have the right to share under the license for the files you change. Keep publisher artwork and other externally licensed material out of the submission unless its terms permit inclusion.
