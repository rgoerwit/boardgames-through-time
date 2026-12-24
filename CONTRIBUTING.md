# Contributing

You can suggest a correction, try an edit on your Mac, or offer a change to the shared poster. If you have spotted a missing game, a hard-to-follow arrow, or a label that seems wrong, start by telling us where it is and what you would change.

## Suggest a correction

Open a GitHub issue, which gives the project one page to discuss and track your suggestion. Copy the version line under the title. For a working proof, include both the code and the “Based on” tag if shown. Name the game and edition, point to the part of the poster you mean, and explain the change in everyday terms. If two games seem connected, describe one thing players do in both and link to the rulebook, a designer interview, or other evidence you found. A question is welcome even if you’re still looking for a source. [Open a poster correction issue](https://github.com/rgoerwit/boardgames-through-time/issues/new/choose)

## Edit and view the poster locally

1. **Get a copy of the project.** Git calls this a clone. It puts the files and their change history in a folder on your computer. If you plan to submit a change and only have read access to the project, start with a fork as described in the next section. [Mac quick start](README.md#mac-quick-start)
2. **Start a branch for your edit.** `main` is the name of the project’s shared version. A feature branch is a separate line of work you can use to try a change and save it without changing `main`. Keep using the same branch if it already contains this edit. Ask Codex to make a branch when you start a new edit, or follow the Terminal steps below.
3. **Make the change and open the PDF.** Try asking Codex, “Check this proposed change against the rulebook, edit the poster, and show me the new PDF. Keep the work on this computer.” If you’re editing the files yourself, the game lists are in `data/` and the drawing code is in `src/`. Run `make` from the project folder and open `build/board-games-through-time.pdf`. Zoom in on the change and the nearby labels and lines. [How the project files fit together](README.md#repository-map)

### Start a branch in Terminal

From a clean clone of the original project, run these commands one at a time. They switch to `main`, bring in the latest changes, and start a new branch. Replace `short-description` with a few words about your edit, separated by hyphens. If you already have edits in progress, keep them on their branch before starting another.

```sh
git switch main
git pull --ff-only
git switch -c feature/short-description
```

If you cloned your fork, use the original project’s current `main` as your starting point. You can ask Codex to check where Git downloads from and where it will send changes before it creates the branch. [GitHub guide to working with forks](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks)

### Build and save your work

From the project folder on a Mac, run these commands one at a time. You can also double-click the PDF in the `build` folder in Finder.

```sh
make
open build/board-games-through-time.pdf
```

Once the PDF looks right, you can stop here for a private copy. To save a version of the edit in Git, run `make release` to refresh the files in `poster/` and `data/reference/`, then run `make check` to verify them. Review the changed files and save the source edits and updated artwork and tables in a **commit**, a snapshot Git records with a short message.

## Share a change on GitHub

1. **Choose where to send your branch.** If you have permission to update this project on GitHub, use its repository. Otherwise, sign in to GitHub and choose **Fork** on the project page. A fork is a copy of the project under your own GitHub account, where you have permission to send changes. Clone your fork for this workflow, or ask Codex to connect your existing local clone to your fork. [GitHub guide to forking](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks/fork-a-repo)
2. **Send your branch.** Once you’ve saved the commit, push the branch. A **push** copies your saved changes from your computer to GitHub. If Git asks for your author name or email, set those first. You can use the no-reply email address from your GitHub settings if you want to keep your personal address private. [Set your commit email](https://docs.github.com/en/account-and-profile/how-tos/email-preferences/setting-your-commit-email-address)
3. **Open a pull request.** This asks the maintainers to review and add your change to the shared poster. On GitHub, choose your feature branch as the source and this project’s `main` as the destination. Explain what changed, why it belongs on the poster, and what you checked. If Codex is helping, ask it to show you the pull request link and explain anything GitHub is waiting for. [GitHub guide to pull requests](https://docs.github.com/en/pull-requests/reference/pull-requests)

### What happens after you open a pull request

GitHub requires one approving review before a pull request can be merged into `main`. A reviewer with write access must approve the latest changes. The person who opened the pull request and the person who last pushed changes to it cannot supply that approval. If you push new changes after approval, the reviewer will need to approve again.

Your branch must also include the latest changes from `main`, the automated poster and secret checks must pass, and all open review conversations must be resolved. When a maintainer merges the pull request, GitHub removes the merged branch from this repository. Your branch on your Mac is still there.

| What you see | What to do |
| --- | --- |
| Codex asks to use the internet on the first build. | You can allow it to download the Python packages, run the build in Terminal, or use the offline instructions. [Build details](README.md#build-details) |
| Git asks for an author name or email, or GitHub asks you to sign in. | Set the name and email you want recorded with the commit, or sign in to the account that owns the fork or has permission to push to the destination. |
| A first contribution from a fork shows **Awaiting approval**. | A maintainer inspects the changes and approves running GitHub’s automated checks. [GitHub guide to fork approvals](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/approve-runs-from-forks) |
| The pull request shows that a review is required. | Ask a reviewer with write access who did not open the request or last push changes to review it. GitHub can require a new approval after another push. |
| A check fails, your branch falls behind, or a review comment is open. | Open the pull request page to see what needs attention. You or Codex can fix the problem and push again. Reply to review comments and work with the reviewer to resolve them. |

## Editorial and print review

Before adding a game, explain either how it stood out in its period or what part of tabletop design it helps a reader understand. Name the edition and give a source. A major game might belong on the timeline. A game that explains one particular branch can often do that job in a close-up and leave more room for labels and arrows. For a standalone card game or video game, name the board game it is connected to and show what carried over. [Inclusion criteria](docs/architecture.md#decide-which-games-earn-a-place) · [Card and video game criteria](docs/architecture.md#include-standalone-card-games-and-video-games) · [Title-by-title review](data/adjacent-format-review.tsv)

For contributors working in the source files:

- Preserve stable game IDs. Use a rulebook, designer statement, or publisher source before changing a comparison into an arrow that claims influence or adaptation.
- Route the strongest links first. Use matching letters where a long line crosses crowded lanes. Check arrowheads, legend samples, secondary lanes, and close-up tabs after a layout change.
- Inspect the changed region and legend of the 48 × 32 inch PDF at actual size. Confirm that the displayed links and their priorities agree with the generated tables.
- Keep private notes, source photos, credentials, tokens, and exploratory exports local. Git ignores `scratch/` and `build/`. Review the files queued for your commit and run a secret scan before pushing.

Read the project instructions before editing the source files. [AI and project instructions](AGENTS.md) · [Editorial and technical architecture](docs/architecture.md) · [Table formats](docs/data-dictionary.md)

## Print releases

Start a release branch from the latest GitHub `main`. Use a pull request to prepare the release so it includes the latest merged poster, source files, README, and contributor guide. A release request authorizes an administrator to use the GitHub override for that PR if required review is blocking it and all required checks have passed.

In the release PR, add one section to [CHANGELOG.md](CHANGELOG.md) with the exact tag and a link to its GitHub release. Use one to three short bullets for changes readers can see or act on. Combine small related changes and use Git history for routine cleanup, checks and dependency maintenance.

In the same PR, run `make` and copy the full hash from the `Artwork SHA-256` line into `PRINT_RELEASE_ARTWORK_SHA256` in [src/poster.py](src/poster.py). Set `PRINT_RELEASE_TAG` to the exact new tag and run `make release`. Check that the tag appears under the title and in the footer. In both print files, check that the footer shows the full, clickable GitHub PDF download URL for that edition. A build with different artwork automatically shows a working-proof code. It also names and links to the configured print release if there is one.

After the PR merges, fetch GitHub's `main` again and confirm that its latest commit contains all the intended changes. Tag that exact commit as `print-YYYY-MM-DD`. For another edition on the same date, use the next suffix, such as `-r2`. Use a branch other than `main` only when explicitly requested.

Download and extract the new tag’s source ZIP. Check that it contains the latest README and contributor guide, then run `make` with the specified fonts. Confirm that the one-page 48 × 32 inch PDF matches the PDF stored at the tag byte for byte. Publish the verified PDF and SVG under the new tag and keep previous releases available. After publishing, check that the URL printed on the poster downloads the same PDF. Reuse the changelog bullets in the release notes and include the reuse credit. [Reuse credit](LICENSES/README.md)

Contribute material you have the right to share under the license for the files you change. Keep publisher artwork and other externally licensed material out of the submission unless its terms permit inclusion.
