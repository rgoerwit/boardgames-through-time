---
name: build-poster
description: Build, verify, or refresh the Board Games Through Time poster from this checkout. Use for requests to run the Mac build, deliver a printable PDF, or regenerate the published artwork and reference TSVs after chart edits.
---

# Build the poster

Run commands from the repository root.

1. Check the setup and help with missing prerequisites. For an extracted source ZIP, help the user select its folder using the [ZIP quick start](../../../README.md#build-from-the-source-zip). For a clone, check Git. For a build, check Make, Python 3.9 or newer with `venv`, and the four font files in the [README build details](../../../README.md#build-details). On a Mac, guide the user through `xcode-select --install` if Apple’s Command Line Tools are missing. Explain what to approve when the system shows the installer.
2. Run `make` from the project folder. Its first run creates `.venv/`, the project's private Python setup, and installs the packages from `requirements.txt`. If the sandbox blocks package downloads, explain the permission prompt or follow the Terminal or offline-cache instructions in the README. Resume the build after setup and report any blocker that persists.
3. For a download or reprint, deliver `build/board-games-through-time.pdf` after the build confirms the single-page 48 × 32 inch PDF. Give the user a clickable absolute path to that PDF. For a local Mac checkout, show `open build/board-games-through-time.pdf` if they need help opening it. For a remote checkout, provide an available download or artifact link. The SVG, PNG preview and reference TSVs are also in `build/`.
4. Run `make check` to verify the committed print files and TSVs without the print fonts. If the edit affects a standalone card game or video game, confirm the printable relationship reaches the board-game endpoint recorded in the [format review](../../../data/adjacent-format-review.tsv). Inspect the map, close-ups and footer for affected mentions. For edits to the chart's content or presentation, also use the [update-poster skill](../update-poster/SKILL.md) to check the affected routes, labels and close-ups against a fresh render.
5. When refreshing the checked-in artwork and reference tables, run `make release` on a feature branch, review those changes and run `make check` again. Verify that the same print tag or working-proof code appears below the title and in the footer. Check that the footer links to the edition’s PDF for a release or the latest published PDF for a working proof. The renderer automatically switches to a working-proof code when the artwork differs from the configured release. Use the release procedure in [CONTRIBUTING.md](../../../CONTRIBUTING.md) for a tagged print edition.
