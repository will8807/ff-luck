# Feature Specification: Fantasy luck score

**Feature Branch**: `001-fantasy-luck-score`  
**Created**: 2025-10-21  
**Status**: Draft  
**Input**: User description: "Create a script that calculates how lucky each fantasy football team is in my league. Luck is calculated based on the matchup you got this week. If you scored the 2nd most points in the league, but played the high scorer, then you are very unlucky. I'd like a luck score, per owner, per week. I'd also like a cumulative luck score for the season for each owner."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Weekly luck per owner (Priority: P1)

As a league manager or owner, I want a per-week luck score for every owner so I can
see how much the matchup contributed to my (un)luck that week.

**Why this priority**: This is the core feature that delivers the user's stated need.

**Independent Test (REQUIRED, authored before implementation)**: A test that ingests a
synthetic week's scoring (owner scores and opponent mapping) and asserts the
computed luck score for each owner matches expected values (see Examples below).
The test MUST fail before implementation.

**Acceptance Scenarios**:

1. **Given** a week where Owner A scores the 2nd-highest points but played Owner B who
   scored the highest, **When** the luck calculation runs, **Then** Owner A's luck score is
   strongly negative (unlucky) relative to league distribution.
2. **Given** a week where Owner C scores the highest and played Owner D who scored
   the lowest, **When** the luck calculation runs, **Then** Owner C's luck score is
   strongly positive (lucky).

### User Story 2 - Cumulative season luck per owner (Priority: P2)

As a league manager, I want a cumulative luck score for each owner across all
played weeks so I can see season-level luck advantage/disadvantage.

**Why this priority**: Provides season insight; depends on weekly calculations.

**Independent Test**: Provide a small set of weekly historical data (2–3 weeks) and
assert the cumulative luck equals the sum (or weighted average, per assumption)
of weekly lucks.

**Acceptance Scenarios**:

1. **Given** 3 weeks of data with known weekly lucks, **When** the cumulative function runs,
   **Then** the season luck equals the arithmetic sum of weekly luck values (default).

### User Story 3 - Export & reporting (Priority: P3)

As a manager I want to export per-week and season luck scores (CSV/JSON) for
analysis or sharing with league members.

**Why this priority**: Useful but not required for core calculations.

**Independent Test**: Generate CSV/JSON output for sample data and assert formatting
and presence of owner/week/score fields.

---

### Edge Cases

- Owners with no matchup (bye week): Luck score should be null/NaN or specifically
  indicated as N/A and not counted in cumulative sums unless the league treats
  byes differently (documented assumption).
- Tied scores between multiple owners: Tie-handling in ranking should be well
  defined (ties treated as equal rank; luck calculation uses average opponent rank).
- Uneven week counts (owner missed weeks): Cumulative score calculation documents
  whether to normalize by weeks played or use raw sum (assumption: raw sum unless
  the user requests normalization).

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The system MUST calculate a weekly luck score for every owner given: the
  set of owner scores for that week and the matchup pairings.
- **FR-002**: The weekly luck calculation MUST be deterministic and documented in the
  spec (formula defined below) so results are reproducible.
- **FR-003**: The system MUST compute a cumulative season luck per owner by summing
  weekly luck scores (default) and expose a normalization option (weeks played)
  as an option.
- **FR-004**: The system MUST export results as CSV and JSON with fields: week, owner,
  points_scored, opponent_owner, opponent_points, weekly_luck, cumulative_luck.
- **FR-005**: The system MUST include unit tests and an integration test that validates
  sample league data end-to-end.

### Luck calculation (defined)

We define weekly luck as: for each owner O in week W,

1. Compute the league-wide rank of points scored for week W (1 = highest score).
2. Compute opponent rank for O's opponent in week W.
3. Owner O's weekly luck = opponent_rank - owner_rank.

This produces a signed integer where positive values indicate luck (you played a
lower-scoring opponent compared to your rank) and negative values indicate
unluckiness. Example: If owner O ranks 2 and opponent ranks 1, weekly luck = 1 - 2 = -1
(unlucky). To make scores easier to compare across leagues of different sizes,
an optional normalized luck score is produced by dividing by (N - 1) where N is the
number of owners that week; normalized luck is in range [-(N-1)/(N-1), (N-1)/(N-1)]
i.e., [-1, 1]. The default returned value is the raw integer; normalization is an
option flag.

Assumptions about ties: When multiple owners tie on points, assign average ranks
(e.g., three-way tie for ranks 2–4 => each gets rank 3.0).

### Key Entities *(include if feature involves data)*

- Owner: identifier (string), display_name (string)
- Week: integer (season week index)
- ScoreRecord: owner_id, week, points_scored, opponent_owner_id
- LuckRecord: owner_id, week, weekly_luck (raw), weekly_luck_normalized, cumulative_luck

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Given a canonical sample dataset (included in tests), the weekly luck
  computation returns expected values for 100% of owners in the sample.
- **SC-002**: The cumulative season luck computation matches the arithmetic sum of
  weekly lucks (or normalized variant when specified) for 100% of sample owners.
- **SC-003**: Exports (CSV/JSON) for a typical league of up to 20 owners complete in
  under 2 seconds on a modern developer machine (informational performance target).
- **SC-004**: Automated tests (unit + one integration) run and pass in CI for the
  sample dataset.

## Assumptions

- Default cumulative method is arithmetic sum; normalization by weeks played is an
  optional output mode.
- Input data is available as a list of ScoreRecord objects for each week with
  explicit opponent mapping; handling of missing data (forfeits/byes) follows the
  Edge Cases section.

## Implementation Notes (non-normative)

- Provide a small reference implementation in Python (script) that reads a CSV of
  scores and pairings and emits CSV/JSON with luck fields.
- CLI usage: `python calc_luck.py --scores scores.csv --out luck.csv [--normalize]`
