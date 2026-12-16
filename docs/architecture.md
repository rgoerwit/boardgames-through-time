# Editorial and technical architecture

## Select from the present and trace backward

The poster is a curated map of how games people play today came to play the way they do. Its visual chronology reads left to right. Its editorial research starts with recognizable current games on the right and works backward through their strongest inputs. Start a revision with dated evidence of play, sales, awards or reach. Keep each signal's audience, channel and dates visible in the register. Use the existing snapshot as a baseline until there is a reason and evidence to advance the coverage window. Keep release dates, later popularity, reissues, prototypes and announced availability distinct.

Give modern cohorts wider bands per year and more slots. An older design earns a station when it explains an important modern branch or provides exceptional historical orientation. Save minor precedents, side branches and historically interesting games with little modern impact for a close-up or the research register. The map's emphasis and print area stay fixed through routine updates. Exhaustive lists, new lanes, new page sizes and sweeping reroutes change the project's scope and merit a separate decision.

## Decide which games earn a place

Every proposed addition to the poster must meet at least one of these criteria. Identify the edition and cite the evidence before editing the artwork.

1. **A leading board game of its decade or period.** Use roughly the top 30 of a meaningful cohort as a starting point. Name the period, measure, audience and source. Prefer comparable evidence of play, sales or reach. For older periods with sparse data, use credible historical evidence of prominence and explain its limits. A broader shortlist can make sense in a period with many more releases if the evidence supports it and the chart has room. Explain the wider cutoff for the cohort before applying it.
2. **An important design landmark or connection.** Show which genre, lineage or play lane the game helps a reader understand and what it explains that existing entries leave out. A formative influence, influential revision or a clear example of how a major play pattern developed can qualify. For standalone card games and video games, also require a documented, substantial link to a named board game under the [adjacent-format criteria](#include-standalone-card-games-and-video-games).

A personal favorite, novelty or a shared theme alone does not qualify. Eligibility earns consideration for limited print space. Compare candidates with nearby entries and preserve legible labels and traceable routes. Use a close-up when an eligible game is useful in a specific branch and would add clutter to the timeline. Preserve lower-priority research in the register. Before placing an isolated modern station, look for a specific precedent, rules comparison or close-up handoff. Preserve an honest gap where evidence is thin.

Before approving a poster addition, reviewers should check the cited rationale against the applicable criterion and the proposed placement. Automated checks verify artwork and data consistency. The evidence and space decisions are part of editorial review.

For a proposed exclusion, identify what lineage would become unclear and consider moving the title to a panel or the register. Record the decision when it would otherwise be easy to reverse in a later edit.

## Use game rules and calibrate evidence

Read as an experienced tabletop player. Compare a concrete decision in both games, including what is chosen, what it costs, who competes for it and what it changes. Check the edition credits, publisher history, rulebook or designer account before relying on a review or comparison from another AI. Evaluate the substance of reader feedback separately from how it is worded. If photos or notes are ambiguous, record the interpretation and confidence and ask only when competing readings would materially change the artwork.

Keep documented influence, adaptation or sequel, title or shared-setting heritage, and rules comparisons distinct. A familiar comparison can suggest influence. Shared authorship, chronological order and similar mechanics each fall short of proving it. Show a strong recognizable comparison with the rules-parallel mark, and record plausible but unconfirmed influence as such in the register or qualified panel prose. Use the relationship legend in the [reconstruction guide](reconstruction.md). If a new mark is ever introduced by agreement, use it on the artwork and verify the legend points to an actual example.

Use one primary play lane plus a secondary fit when it helps explain a hybrid. Trade & networks describes routes, exchange and shared infrastructure. Actions & engines describes action selection and building productive capabilities. Brass legitimately fits both.

## Include standalone card games and video games

A standalone card game or video game earns a place on the timeline, in a close-up, or in the footer when a sourced connection explains a substantial part of a board-game lineage. Identify the board-game endpoint and the design idea or adaptation that connects them. A documented chain is eligible when the relevant design idea can be traced through each step to the board game. Popularity, shared branding and rules resemblance alone are insufficient. Preserve the evidence type when drawing the link.

Check the rules of the particular edition before deciding that a card-driven game is standalone. Cards can form a rule-bearing board, as in Codenames’ keyed grid or Castle Combo’s placement grid. A score track or a mat used to organize piles is insufficient on its own. Record the decision, source, and any board-game endpoint in the [title-by-title review](../data/adjacent-format-review.tsv). Use the Archive role for research worth keeping off the poster. Apply the same criteria to new proposals and existing titles.

## Allocate limited print space

Rank each input by how much it explains the target's play. Promote the strongest route to the main map when the reader can trace it at print size. Use matching lettered continuations for long or crowded routes, especially across the Cards and Actions lanes. Prefer one clear comparison annotation for a pair and use the close-ups for other significant inputs. Keep weak or repetitive parallels in the register. Preserve the poster's connection-rich character by improving a route before dropping it. Proof each affected station, both ends of any route and the blue tab's actual close-up.

## Handle requests for more density or a different organizing scheme

When a request would pack substantially more boxes or links onto the main grid, explain the print trade-off before editing. More boxes can make the poster look more informative, but they leave less room for legible labels, traceable arrows and unambiguous crossings. Test the most crowded affected area at actual size. Offer a smaller selection of nodes, a close-up, or a register entry if the requested additions would make routes harder to follow.

Keep chronology as the main reading axis. Date bands help readers who know a few games find familiar landmarks and see which ideas came earlier and how they changed. Play lanes and rules parallels add affinities without asking readers to already know the taxonomy. An affinity-only view may suit experienced gamers exploring similarities. Offer it as a separate index or prototype if that serves the request. Explain the audience and navigation trade-offs and get agreement before replacing the canonical timeline or substantially increasing its density.

## Help contributors through the workflow

Treat a local feature branch and working PDF as useful deliverables for a person trying an edit. Reserve the pull request workflow for someone who wants to share their changes with the project. For new contributors, explain where the files and commits live at each step, how to open the generated PDF, and which action moves the work from a local checkout to GitHub. A build permission prompt, a maintainer's approval to run fork checks, and permission to merge a PR involve different actions and people. Use [the contributor guide](../CONTRIBUTING.md) for the current process and check live GitHub status before saying which person needs to act.

## Source-to-output map

```text
data/ editable TSVs + src/poster.py + src/genre_panels.py
        → generated PDF and SVG in build/
        → lineage audit and exporters → preview and reference tables in build/
        → make release → checked-in poster/ and data/reference/
```

| Change | Review and update |
| --- | --- |
| Add or exclude a title or edition | Update the appropriate `data/*games.tsv` batch. Review `poster-roles.tsv` for its effective display role. Check any `modern-guide.tsv` profile and the play-family mappings in `src/lineage_audit.py`. For a main-map station, check row placement and date in `src/poster.py`, panel tabs, and related connectors, comparisons and notes. A title kept only for documented context can stay in the register. |
| Revise a primary family or secondary fit | Review `modern-guide.tsv` and `src/lineage_audit.py` for the finer play family. Use `revision-lanes.tsv` for a display-lane override and `cross-lanes.tsv` for an “Also” annotation. Check the target lane, panel and nearby routes. |
| Correct the printed name, date, note or legend | Update the roster for factual corrections. Inspect `SHORT_TITLES`, `stamp()`, `NOTE`, the legend definitions and the affected close-up in `src/` for separate print wording. If a game ID is already valid, keep it stable through a rename. |
| Add, remove or reclassify a relationship | Edit the applicable `data/*relationships.tsv` row and source. Update input ranking and caption checks in `src/lineage_audit.py` where relevant. Update `poster-connectors.tsv` for a main-map route, `src/genre_panels.py` for a close-up, or both. For a parallel, check both comparison tables and the isolate handoff table. |
| Change the print edition | Set the release tag and artwork fingerprint in `src/poster.py` before generating the tagged artwork. The footer shows the edition and its exact GitHub PDF URL. Changes to the rendered chart automatically produce a working-proof code. Follow the [release steps](../CONTRIBUTING.md#print-releases). |
| Change popularity evidence or the coverage window | Update `play-snapshot.tsv` or the relevant roster evidence, retaining the source and observation window. When the scope advances, review the title/subtitle, date bounds, labels, footer source note and chronology docs together. |
| Record an editorial decision | Use `evidence-review.tsv` for a contested reading or attribution and `wall-priority.tsv` for a review of which close-up inputs deserve map space. Edit the relevant source rows and geometry when a decision changes the artwork. |

The [data dictionary](data-dictionary.md) gives the exact input and export inventory. The [reconstruction guide](reconstruction.md) is the reference for taxonomy, date bands, marks, examples and dimensions. Search for a game's stable ID across `data/` and `src/` before removing or renaming it. Preserve released evidence and dates as historical snapshots when advancing them. Changes to the generator or chart data regenerate affected outputs through `make release` on a feature branch. Check the diffs, run `make check`, proof altered artwork, and use a pull request to change `main`.
