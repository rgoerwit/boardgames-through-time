---
name: build-poster
description: Build, verify, or refresh the Board Games Through Time poster from this checkout. Use for requests to run the Mac build, deliver a printable PDF, or regenerate the published artwork and reference TSVs after chart edits.
---

# Build the poster

Run commands from the repository root.

1. Run `make`. It creates a local Python environment when needed, generates the poster and audits the map against the relationship data. If setup fails, use the prerequisites and font guidance in [README.md](../../../README.md). Report the actual blocker if the local build cannot complete.
2. For a download or reprint, deliver `build/board-games-through-time.pdf` after the build confirms the single-page 48 × 32 inch PDF. The SVG, PNG preview and reference TSVs are also in `build/`.
3. After a chart edit, read [docs/reconstruction.md](../../../docs/reconstruction.md) and inspect the changed region in the rendered poster. Check boxes, arrow styles, lettered continuations and any affected close-up against the legend. Compare generated TSV changes with the intended data changes.
4. When the requested change belongs in the repository's published poster, run `make release` on a feature branch, then review the updated files in `poster/` and `data/reference/`. Use the pull request workflow in [CONTRIBUTING.md](../../../CONTRIBUTING.md).
