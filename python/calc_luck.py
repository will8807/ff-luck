import json
import os
def load_yahoo_api_credentials(path: str = "yahoo_api_credentials.json") -> dict:
    """
    Load Yahoo Fantasy API credentials from a JSON file.
    """
    if not os.path.exists(path):
        raise FileNotFoundError(f"Credentials file not found: {path}")
    with open(path, "r") as f:
        creds = json.load(f)
    required = ["league_id", "season", "consumer_key", "consumer_secret", "access_token", "access_token_secret"]
    for key in required:
        if key not in creds:
            raise KeyError(f"Missing required credential: {key}")
    return creds

import pandas as pd
from typing import Dict, Any

# Yahoo Fantasy API integration
try:
    from yahoo_fantasy_api import League
except ImportError:
    League = None  # Placeholder if package not installed

def fetch_yahoo_league_scores(league_id: str, season: int, week: int, consumer_key: str, consumer_secret: str, access_token: str, access_token_secret: str) -> pd.DataFrame:
    """
    Fetch owner scores and matchups from Yahoo Fantasy API for a given league, season, and week.
    Returns a DataFrame with columns: owner_id, display_name, week, points_scored, opponent_owner_id
    """
    if League is None:
        raise ImportError("yahoo_fantasy_api package is not installed.")
    # Authenticate and create League object
    lg = League(consumer_key, consumer_secret, access_token, access_token_secret, league_id)
    # Fetch team info
    teams = lg.teams()
    # Fetch matchups and scores
    week_scores = []
    for team_id, team_info in teams.items():
        owner_id = team_info['team_key']
        display_name = team_info.get('name', owner_id)
        matchup = lg.matchups(team_id, week)
        points_scored = matchup.get('points', 0)
        opponent_owner_id = matchup.get('opponent_team_key', None)
        week_scores.append({
            'owner_id': owner_id,
            'display_name': display_name,
            'week': week,
            'points_scored': float(points_scored),
            'opponent_owner_id': opponent_owner_id
        })
    return pd.DataFrame(week_scores)


def calculate_weekly_luck(scores: pd.DataFrame, week: int) -> Dict[str, Dict[str, Any]]:
    # Filter scores for the given week
    week_scores = scores[scores['week'] == week] if 'week' in scores.columns else scores
    # Compute ranks (ties get average rank)
    week_scores = week_scores.copy()
    week_scores['rank'] = week_scores['points_scored'].rank(method='average', ascending=False)
    # Map owner_id to rank
    owner_ranks = dict(zip(week_scores['owner_id'], week_scores['rank']))
    # Map owner_id to opponent_owner_id
    opponent_map = dict(zip(week_scores['owner_id'], week_scores['opponent_owner_id']))
    # Map opponent_owner_id to rank
    opponent_ranks = {oid: owner_ranks.get(opponent_map[oid], None) for oid in week_scores['owner_id']}
    # Calculate luck: opponent_rank - owner_rank
    result = {}
    for oid in week_scores['owner_id']:
        owner_rank = owner_ranks[oid]
        opp_rank = opponent_ranks[oid]
        if opp_rank is None:
            weekly_luck = None  # Bye week or missing opponent
        else:
            weekly_luck = opp_rank - owner_rank
        result[oid] = {
            'weekly_luck': weekly_luck,
            'owner_rank': owner_rank,
            'opponent_rank': opp_rank
        }
    return result


def calculate_cumulative_luck(scores: pd.DataFrame) -> Dict[str, float]:
    # Group by owner_id and sum weekly_luck
    grouped = scores.groupby('owner_id')['weekly_luck'].sum()
    return grouped.to_dict()


def export_luck_scores_to_csv(scores: pd.DataFrame, output_path: str):
    """
    Export scores DataFrame to CSV with required fields.
    """
    # Ensure required columns exist
    required = ['owner_id', 'display_name', 'week', 'points_scored', 'opponent_owner_id', 'weekly_luck']
    for col in required:
        if col not in scores.columns:
            scores[col] = None
    scores.to_csv(output_path, index=False)


def export_luck_scores_to_json(scores: pd.DataFrame, output_path: str):
    """
    Export scores DataFrame to JSON with required fields.
    """
    # Ensure required columns exist
    required = ['owner_id', 'display_name', 'week', 'points_scored', 'opponent_owner_id', 'weekly_luck']
    for col in required:
        if col not in scores.columns:
            scores[col] = None
    scores.to_json(output_path, orient='records', lines=False)
