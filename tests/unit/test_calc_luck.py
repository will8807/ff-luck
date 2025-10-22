import pytest
import pandas as pd
from python.calc_luck import calculate_weekly_luck

# Synthetic test data for one week
# Owners: A, B, C, D
# Scores: 120, 150, 90, 80
# Matchups: A vs B, C vs D
# Expected ranks: B(1), A(2), C(3), D(4)
# Expected luck: A played B (1-2 = -1), B played A (2-1 = 1), C played D (4-3 = 1), D played C (3-4 = -1)

def test_weekly_luck_synthetic():
    scores = pd.DataFrame({
        'owner_id': ['A', 'B', 'C', 'D'],
        'points_scored': [120, 150, 90, 80],
        'opponent_owner_id': ['B', 'A', 'D', 'C']
    })
    week = 1
    luck = calculate_weekly_luck(scores, week)
    # Fails before implementation
    assert luck['A']['weekly_luck'] == -1
    assert luck['B']['weekly_luck'] == 1
    assert luck['C']['weekly_luck'] == 1
    assert luck['D']['weekly_luck'] == -1


def test_cumulative_luck_synthetic():
    # Synthetic multi-week data
    # Week 1: A(-1), B(1), C(1), D(-1)
    # Week 2: A(2), B(-2), C(0), D(0)
    # Expected cumulative: A(1), B(-1), C(1), D(-1)
    scores = pd.DataFrame({
        'owner_id': ['A', 'B', 'C', 'D', 'A', 'B', 'C', 'D'],
        'week': [1, 1, 1, 1, 2, 2, 2, 2],
        'weekly_luck': [-1, 1, 1, -1, 2, -2, 0, 0]
    })
    from python.calc_luck import calculate_cumulative_luck
    cumulative = calculate_cumulative_luck(scores)
    # Fails before implementation
    assert cumulative['A'] == 1
    assert cumulative['B'] == -1
    assert cumulative['C'] == 1
    assert cumulative['D'] == -1
