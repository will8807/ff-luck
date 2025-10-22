# Tasks: Fantasy luck score

## Phase 1: Data Processing (Python)

- [ ] Author failing unit test for weekly luck calculation (synthetic data)
- [ ] Author failing unit test for cumulative season luck calculation
- [ ] Implement `calc_luck.py` to ingest scores CSV and output luck scores (CSV/JSON)
- [ ] Implement weekly luck calculation (per spec)
- [ ] Implement cumulative luck calculation (per spec)
- [ ] Handle edge cases: byes, ties, missing data
- [ ] Export results as CSV and JSON
- [ ] Pass all unit and integration tests

## Phase 2: Static Web Page (Frontend)

- [ ] Author failing Jest test for frontend data load and display
- [ ] Create `web/index.html` with basic structure and placeholders
- [ ] Create `web/assets/style.css` for visual styling
- [ ] Implement JS to load CSV/JSON and render tables/charts
- [ ] Integrate D3.js or Chart.js for visualizations
- [ ] Display weekly and cumulative luck scores per owner
- [ ] Add UI for toggling normalization and week selection
- [ ] Polish UI for clarity and readability
- [ ] Pass all frontend Jest tests

## Phase 3: Integration & Export

- [ ] Validate end-to-end flow: Python script → CSV/JSON → frontend display
- [ ] Document CLI usage and web hosting steps in `README.md`
- [ ] Confirm performance target (<2s load for 20 owners, 1 season)
- [ ] Prepare for GitHub Pages deployment

## Constitution Gates

- [ ] Spec-first: All code/tests traceable to spec
- [ ] Test-first: All features gated by failing test before implementation
- [ ] Contract/integration tests for public data formats
- [ ] Semantic versioning and governance notes
