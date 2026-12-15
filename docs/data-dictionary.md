# Data dictionary

Tables are UTF-8 TSV with one header row. Game IDs join the tables. The catalog is editorial. A roster placement or relationship placement in an input preserves its editorial note, while the generated tables report audited drawing locations. Source fields can hold several space-separated URLs.

| Editable file | Records |
| --- | --- |
| `games.tsv`, `modern-games.tsv`, `review-games.tsv`, `present-games.tsv`, `revision-games.tsv`, `euro-games.tsv`, `genre-games.tsv` | Roster batches with named edition, date, original era/placement/lane, play description, mechanics and evidence. Later batches can supersede a record with the same ID. File order is in src/poster.py. |
| `relationships.tsv` and the six matching prefixed `*-relationships.tsv` files | Earlier and later game IDs, relationship type, contribution, editorial placement, source and limits of the claim. |
| `modern-guide.tsv` | Modern play family, player fit, complexity and play experience. |
| `play-snapshot.tsv` | Ordinal rank, game ID and reported plays in the November 27, 2026 snapshot. |
| `poster-roles.tsv`, `revision-lanes.tsv`, `cross-lanes.tsv` | Resolve inclusion, primary lane override and secondary lane. Group lists use comma-separated game IDs. |
| `poster-connectors.tsv` | Direct arrow or continuation letter for pairs on the main map. |
| `map-comparisons.tsv`, `map-comparison-display.tsv` | Non-directional analogies and evidence, with printed mode and which game cards carry the cue. |
| `map-isolate-sources.tsv` | Brief handoff for a game without a routed lineage on the main grid. |
| `wall-priority.tsv` | Reasons for keeping or promoting the strongest input for 17 games with close-up coverage. |
| `evidence-review.tsv` | Resolved criticisms, uncertain interpretations, and source links. |
| `adjacent-format-review.tsv` | Title-by-title decisions for standalone card games, video games and borderline tabletop formats. `Lineage` lists the board-game endpoint IDs. `Board format` describes the game’s rule-bearing play area. `Archive` preserves research while excluding the title from the poster. |

Roster evidence codes distinguish documented reach (R), awards or dated hobby participation (A), durable cultural presence (C), and retained lineage/context titles (L). Check the audience window and scope alongside the code.

| Generated file under `data/reference/` | Records |
| --- | --- |
| `game-roster.tsv` | Consolidated research roster with resolved taxonomy and poster role. |
| `game-lineage.tsv` | Game, primary play family, lane and other audit fields, then repeated groups of input ID, title, type, contribution and rendered placement in priority order. |
| `ranked-inputs.tsv` | Same ranked inputs in one-row-per-input form with source URL. |
| `relationships.tsv` | Unified evidence register including rules comparisons and unranked context, with audited placement where available. |
| `lanes.tsv`, `chronology.tsv` | Taxonomy, colors, panel associations, time spans and station counts. |
| `map-stations.tsv`, `map-routes.tsv`, `close-up-rows.tsv` | Exact box geometry and printed text, direct and lettered connections, and ordered panel rows. Use the SVG groups for the exact line paths. |
