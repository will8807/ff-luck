
# Research: Fantasy luck score

## Decision: Static web page for visualization
- Rationale: Enables easy sharing and hosting on GitHub Pages; no backend required.
- Alternatives considered: Server-rendered dashboard (rejected for simplicity), spreadsheet-based reporting (less visual impact).

## Decision: Data processing in Python
- Rationale: Python is well-suited for CSV manipulation and luck calculation logic.
- Alternatives considered: JS-only pipeline (less robust for data wrangling).

## Decision: Visualization with D3.js or Chart.js
- Rationale: Both libraries are popular for interactive charts; Chart.js is simpler for basic bar/line charts, D3.js offers more flexibility.
- Alternatives considered: Google Charts (less customizable), raw SVG (more work).

## Decision: CSV/JSON as data interchange
- Rationale: CSV is easy to generate and load; JSON enables richer data for frontend.
- Alternatives considered: direct JS data embedding (less flexible for updates).

## Decision: Testing with pytest/Jest
- Rationale: Ensures correctness of calculations and UI rendering.
- Alternatives considered: Manual testing (not robust).

## Decision: Yahoo Fantasy API integration for data fetching
- Rationale: Yahoo Fantasy Sports API provides owner, score, and matchup data directly from the league platform, enabling automation and accuracy.
- Alternatives considered: Manual CSV export, other fantasy APIs (ESPN, Sleeper).

## Best practices for Yahoo Fantasy API integration in Python
- Decision: Use `yahoo_fantasy_api` Python package (https://github.com/insanum/yahoo_fantasy_api)
- Rationale: Well-documented, supports OAuth2, handles league/owner/score queries.
- Alternatives considered: Direct HTTP requests, custom wrappers.

## Authentication and rate limits
- Decision: Use OAuth2 authentication via `yahoo_fantasy_api` package
- Rationale: Required by Yahoo; package simplifies token management
- Alternatives considered: Manual OAuth2 flow

## Data format returned by Yahoo Fantasy API
- Decision: Data returned as Python objects (dicts/lists) with owner, score, matchup fields
- Rationale: Package abstracts API responses into usable Python structures
- Alternatives considered: Manual parsing of raw JSON

## Handling missing/incomplete data
- Decision: Implement error handling for missing owners, scores, or matchups; log and skip incomplete records
- Rationale: Ensures robustness and matches spec edge case requirements
- Alternatives considered: Fail on missing data, require manual correction

## Summary
- Use `yahoo_fantasy_api` Python package for all Yahoo Fantasy API interactions
- Authenticate via OAuth2 (user must create Yahoo app and provide credentials)
- Fetch owner, score, and matchup data for each week
- Handle missing/incomplete data per spec edge cases
- Export results as CSV/JSON for frontend
