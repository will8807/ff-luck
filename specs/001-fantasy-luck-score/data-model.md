# Data Model: Fantasy luck score

## Entities

### Owner
- identifier: string
- display_name: string

### Week
- week_index: integer

### ScoreRecord
- owner_id: string
- week: integer
- points_scored: float
- opponent_owner_id: string

### LuckRecord
- owner_id: string
- week: integer
- weekly_luck: float
- weekly_luck_normalized: float
- cumulative_luck: float

## Relationships
- Each ScoreRecord links an owner to a week and opponent.
- Each LuckRecord links an owner to a week and cumulative score.

## Validation Rules
- Points scored must be non-negative.
- Owner IDs must be unique per season.
- Weeks must be sequential integers.
- Luck calculation must follow spec formula.
