---
name: update-poster
description: Review and implement changes to Board Games Through Time, including proposed games, exclusions, relabeling, play lanes, lineages, relationship types and annotated print corrections. Use build-poster for a print of the current chart.
---

# Update the poster

1. Read [the editorial architecture and source-to-output map](../../../docs/architecture.md) and the relevant sections of [the reconstruction guide](../../../docs/reconstruction.md). Start with titles that matter to current players and trace their strongest predecessors. Keep the map selective and recent-heavy through ordinary revisions.
2. Translate the request into concrete proposals. Inspect the current PDF or SVG and search the roster, game-lineage table and evidence register. For an addition or removal, identify the named edition, what play or lineage story the change would explain and whether the map, a close-up or just the register is the best home. If a proposed relationship is ambiguous, verify the actual rules and distinguish a documented input from a resemblance. Note consequential assumptions or uncertain readings.
3. On a feature branch, use the file map to edit the authoritative tables or generator. Check all references to the affected stable IDs, including overrides, ranks, connector endpoints, comparison placement and panel captions. Use local layout changes and matched continuation letters to preserve traceability. Keep unrelated editorial and layout decisions intact.
4. Apply the [build-poster workflow](../build-poster/SKILL.md) to refresh the affected outputs. Check the resulting lineage and route tables, visually proof changed regions at print size and run `make check`. In the pull request, summarize adopted changes, important suggestions left in a panel or the register, evidence and any remaining uncertainty.

For a request to add many boxes or replace the date bands with affinity groups, explain the readability and navigation costs before changing the layout. Use [the architecture guidance on redesigns](../../../docs/architecture.md#handle-requests-for-more-density-or-a-different-organizing-scheme) to suggest a smaller addition, a close-up, or a separate affinity view. Confirm a redesign before changing the canonical poster's audience or navigation.
