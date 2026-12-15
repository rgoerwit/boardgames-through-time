# Board Games Through Time

Read [README.md](README.md) for setup. This poster starts with games people play now and traces their strongest predecessors. Preserve its recent-weighted chronology, selective roster, evidence distinctions and readable routes. Read [the editorial architecture](docs/architecture.md) before making chart changes.

- Use [update-poster](.agents/skills/update-poster/SKILL.md) for additions, exclusions, labels, taxonomy, relationships or annotated print feedback. It points to the authoritative files and affected outputs.
- Use [build-poster](.agents/skills/build-poster/SKILL.md) for rendering, print verification and refreshing release files. Run `make` from the checkout and deliver `build/board-games-through-time.pdf` for a copy of the current poster.
- Use [CONTRIBUTING.md](CONTRIBUTING.md) for the protected-main pull request workflow. Preserve stable game IDs and edit source inputs before regenerating outputs. Keep private photos, notes and scratch files outside tracked paths.

When a user asks to build from source, help set up what is missing. Check Git if a clone is needed, and check Make, Python with `venv`, and the poster fonts before building. On a first run, use `make` to create the local `.venv/` and install the packages in `requirements.txt`. If installation or network access needs user action, explain what the prompt is for and continue the build once it is resolved. Use the [Mac quick start](README.md#mac-quick-start) for plain-language guidance.

For contributor requests, follow [the architecture's contributor guidance](docs/architecture.md#help-contributors-through-the-workflow) and help manage the Git and build steps described in [CONTRIBUTING.md](CONTRIBUTING.md). Start by checking the checkout and current branch. Reuse a feature branch for the same edit or create one from current `main` for new work, preserving existing edits. Explain branches and pull requests in plain language when the user is new. State whether the work is local, pushed to GitHub, or in a PR, and share the absolute path to any verified local PDF. When an action needs approval, name the specific prompt, who can approve it, and what that approval enables. Respect the user's choice to keep work local or share it, and ask before publishing when that choice is unclear.

Every tagged print PDF must show its exact tag and the direct GitHub download URL for that edition in the footer. Make the URL clickable in both PDF and SVG. For unpublished artwork, label it as a working proof and link to the latest published PDF for reference. Follow the [release procedure](CONTRIBUTING.md#print-releases) when setting or clearing the tag.

For a tagged print release, add a matching entry in [CHANGELOG.md](CHANGELOG.md). Keep it to one to three short bullets about changes readers can see or act on. Use the [release procedure](CONTRIBUTING.md#print-releases) to publish under the same GitHub tag.
