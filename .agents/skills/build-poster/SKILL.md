---
name: build-poster
description: Build, verify, or refresh the Board Games Through Time poster from this checkout. Use for requests to run the Mac build, deliver a printable PDF, or regenerate the published artwork and reference TSVs after chart edits.
---

# Build the poster

Run commands from the repository root.

1. Run `make`. It creates a local Python environment when needed, generates the poster and audits the map against the relationship data. If setup fails, use the prerequisites and font guidance in [README.md](../../../README.md). If first-run installation pauses on network permission, explain what the user is approving and point to the Terminal or offline-cache option. Report the actual blocker if the build cannot complete.
2. For a download or reprint, deliver `build/board-games-through-time.pdf` after the build confirms the single-page 48 × 32 inch PDF. Give the user a clickable absolute path to that PDF. For a local Mac checkout, show `open build/board-games-through-time.pdf` if they need help opening it. For a remote checkout, provide an available download or artifact link. The SVG, PNG preview and reference TSVs are also in `build/`.
3. Run `make check` to verify the committed print files and TSVs without the print fonts. For edits to the chart's content or presentation, also use the [update-poster skill](../update-poster/SKILL.md) to check the affected routes, labels and close-ups against a fresh render.
4. When refreshing the checked-in artwork and reference tables, run `make release` on a feature branch, review those changes and run `make check` again. Use the release procedure in [CONTRIBUTING.md](../../../CONTRIBUTING.md) for a tagged print edition.
