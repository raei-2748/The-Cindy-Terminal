# Cindy Terminal

A small terminal for bushfire risk and funding decisions at council level. It is built on CINDER v2, a model that ranks all 540 Australian councils by how likely they are to lose homes to bushfire, using public facts known on 1 September each year.

Use it online at https://raei-2748.github.io/The-Cindy-Terminal/ or open `index.html` in any browser. It is one offline file, so no install or internet connection is needed.

## Screens

1. **Overview** starts with a council name search and four tasks (check my council, screen the watch list, test a project budget, print a profile). It shows a clickable national map, the watch list by state, your council once you have picked one (remembered on that computer) and the councils that are new on the 2026-27 watch list.
2. **Council** opens a council with a breadcrumb, an LGA code, a one-sentence verdict, a line of all 540 councils in rank order with yours marked and common questions. A metadata strip shows the national rank, the state rank, last season's rank and the change. "How it compares" sets the council against the rest of its state, all other councils, the watch list or any single council. Below are a map with a Table tab (state or Australia), past seasons, the councils ranked nearby in the same state and a Notes block with a suggested citation. You can copy a link to the council or open its report.
3. **Screener** lists all 540 councils with preset lists (watch list, all, new this season, rose 50+ places, lost homes in 2025-26). You can filter by state and name, switch between Overview and Past seasons columns, sort any column and export the rows as CSV. The CSV header carries the frozen list's SHA-256.
4. **Project planner** takes a mitigation project, its two-year costs, the grant and the council budget. It shows the council cash needed if the grant is approved and if it falls through, year by year. Inputs are saved in the browser.
5. **Reports** prints either a council risk profile (summary, benchmark, past seasons, nearby councils, limits) or a project decision brief from the plan. Print it or save it as PDF.
6. **About the data** explains the model and shows the tests on unseen seasons, the limits and the 23 facts the model reads.

Press `/` to search councils or jump to a screen.

## Real versus demo

Every block carries a label.

| Label | What it is |
|---|---|
| CINDER result | 2026-27 and 2025-26 ranks, Black Summer held-out ranks and homes lost, 2025-26 homes lost. Copied from locked CINDER v2 result files. |
| Established finding | The model description, the test table (including 0.85 AUC) and the limits, as worded in the CINDER research report and one-page summary (December 2026). |
| Your input | Project name, costs, grant, budget and recommendation typed by the user. |
| Calculated | Council cash needed, shortfalls and the schedule, all plain arithmetic on the user's inputs. |
| Demo example | The Bega Valley community hall project and its dollar amounts. These are illustrative, not a real council proposal. |

A rank compares councils with each other. The terminal never turns a rank into a probability or a dollar forecast, and never estimates the losses a project would avoid.

## Rebuild

`template.html` holds the page and `build.py` fills in the data. `build.py` reads the locked data from the CINDER research project, so it only runs inside that project. It refuses to build unless the 2026-27 list matches its frozen SHA-256 (`c6cdc9ce…a4081a`, frozen 2 November 2026).

## Design references

The interface was reverse-engineered from public pages with REA (reverse-engineer-anything), using its browser captures of each page's structure and accessibility tree. Only patterns were reused. No code, assets, text or branding were copied.

- Wildfire Risk to Communities (US Forest Service): a one-sentence comparison with a level mark, place search first, map, common questions.
- Your Council NSW (NSW Office of Local Government): task entry points beside a map of councils.
- FEMA Resilience Analysis and Planning Tool: start points by role; share and print as first-class actions.
- .id community profiles (Australian councils): a plain-English headline sentence over each page, an Area vs Benchmark bar, tables with area, benchmark and difference columns, a source line under every table, and report downloads. Cindy's council page now has a "How it compares" card against the rest of the state, all Australia, the watch list or any single council.
- Australian Disaster Resilience Index: generate a report for a chosen area.
- TradingView stock screener: preset lists, filter row with Reset, column-set tabs over a dense sortable table.
- FRED series page (St. Louis Fed): breadcrumb, title with a code chip, a latest-value line, and a Notes block with source, units, frequency and suggested citation.
- Our World in Data grapher: Map / Table tabs on the chart card, data source and note lines under it, and a "What you should know about this data" section.
