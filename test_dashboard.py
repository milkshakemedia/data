#!/usr/bin/env python3
"""
Test script for sports dashboard data loading
"""

import pandas as pd
import requests
from io import StringIO

def test_nfl_data():
    """Test NFL data fetching"""
    print("Testing NFL data fetch...")
    try:
        url = "https://projects.fivethirtyeight.com/nfl-api/nfl_elo.csv"
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        df = pd.read_csv(StringIO(response.text))
        print(f"✓ NFL data loaded successfully!")
        print(f"  - Total games: {len(df):,}")
        print(f"  - Columns: {', '.join(df.columns[:5])}...")
        print(f"  - Date range: {df['date'].min()} to {df['date'].max()}")
        return True
    except Exception as e:
        print(f"✗ Error loading NFL data: {e}")
        return False

def test_nba_data():
    """Test NBA data loading"""
    print("\nTesting NBA data load...")
    try:
        df = pd.read_csv('nba-elo/nbaallelo.csv')
        print(f"✓ NBA data loaded successfully!")
        print(f"  - Total games: {len(df):,}")
        print(f"  - Columns: {', '.join(df.columns[:5])}...")
        print(f"  - Date range: {df['date_game'].min()} to {df['date_game'].max()}")
        print(f"  - Unique teams: {df['team_id'].nunique()}")
        return True
    except Exception as e:
        print(f"✗ Error loading NBA data: {e}")
        return False

def test_data_processing():
    """Test data processing functions"""
    print("\nTesting data processing...")
    try:
        # Test with NBA data (local, faster)
        df = pd.read_csv('nba-elo/nbaallelo.csv')
        df['date_game'] = pd.to_datetime(df['date_game'])

        # Get recent ratings
        latest_date = df['date_game'].max()
        recent_games = df[df['date_game'] == latest_date]
        current_ratings = recent_games.groupby('team_id')['elo_n'].last().reset_index()
        current_ratings.columns = ['team', 'elo']
        current_ratings = current_ratings.sort_values('elo', ascending=False)

        print(f"✓ Data processing successful!")
        print(f"\nTop 5 NBA teams by ELO rating:")
        for idx, row in current_ratings.head(5).iterrows():
            print(f"  {row['team']}: {row['elo']:.1f}")

        return True
    except Exception as e:
        print(f"✗ Error processing data: {e}")
        return False

if __name__ == "__main__":
    print("=" * 60)
    print("FiveThirtyEight Sports Dashboard - Data Test")
    print("=" * 60)

    results = []
    results.append(test_nfl_data())
    results.append(test_nba_data())
    results.append(test_data_processing())

    print("\n" + "=" * 60)
    if all(results):
        print("✓ All tests passed! Dashboard is ready to run.")
        print("\nTo start the dashboard, run:")
        print("  streamlit run sports_dashboard.py")
    else:
        print("✗ Some tests failed. Please check the errors above.")
    print("=" * 60)
