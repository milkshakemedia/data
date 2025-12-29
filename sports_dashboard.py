#!/usr/bin/env python3
"""
FiveThirtyEight ELO Sports Dashboard
Live dashboard showing NFL and NBA team ratings and predictions
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import requests
from io import StringIO

# Page configuration
st.set_page_config(
    page_title="FiveThirtyEight ELO Sports Dashboard",
    page_icon="🏈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #FF6B35;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 0.5rem 0;
    }
    </style>
""", unsafe_allow_html=True)

# Cache data fetching functions
@st.cache_data(ttl=3600)  # Cache for 1 hour
def fetch_nfl_data():
    """Fetch NFL ELO data from FiveThirtyEight API"""
    try:
        url = "https://projects.fivethirtyeight.com/nfl-api/nfl_elo.csv"
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        df = pd.read_csv(StringIO(response.text))
        df['date'] = pd.to_datetime(df['date'])
        return df
    except Exception as e:
        st.error(f"Error fetching NFL data: {e}")
        return None

@st.cache_data
def load_nba_data():
    """Load NBA ELO data from local file"""
    try:
        df = pd.read_csv('nba-elo/nbaallelo.csv')
        df['date_game'] = pd.to_datetime(df['date_game'])
        return df
    except Exception as e:
        st.error(f"Error loading NBA data: {e}")
        return None

def get_current_elo_ratings(df, sport='NFL'):
    """Get most recent ELO ratings for all teams"""
    if sport == 'NFL':
        # Get the most recent date
        latest_date = df['date'].max()
        recent_games = df[df['date'] == latest_date]

        # Get latest ratings for each team
        team1_ratings = recent_games[['team1', 'elo1_post']].rename(
            columns={'team1': 'team', 'elo1_post': 'elo'}
        )
        team2_ratings = recent_games[['team2', 'elo2_post']].rename(
            columns={'team2': 'team', 'elo2_post': 'elo'}
        )

        all_ratings = pd.concat([team1_ratings, team2_ratings])
        current_ratings = all_ratings.groupby('team')['elo'].last().reset_index()

    else:  # NBA
        latest_date = df['date_game'].max()
        recent_games = df[df['date_game'] == latest_date]
        current_ratings = recent_games.groupby('team_id')['elo_n'].last().reset_index()
        current_ratings.columns = ['team', 'elo']

    return current_ratings.sort_values('elo', ascending=False)

def plot_team_elo_history(df, team, sport='NFL'):
    """Plot ELO rating history for a specific team"""
    if sport == 'NFL':
        team_games = df[(df['team1'] == team) | (df['team2'] == team)].copy()

        # Extract ELO for the team
        team_games['team_elo'] = team_games.apply(
            lambda row: row['elo1_post'] if row['team1'] == team else row['elo2_post'],
            axis=1
        )

        fig = px.line(
            team_games,
            x='date',
            y='team_elo',
            title=f'{team} ELO Rating Over Time',
            labels={'team_elo': 'ELO Rating', 'date': 'Date'}
        )

    else:  # NBA
        team_games = df[df['team_id'] == team].copy()

        fig = px.line(
            team_games,
            x='date_game',
            y='elo_n',
            title=f'{team} ELO Rating History',
            labels={'elo_n': 'ELO Rating', 'date_game': 'Date'}
        )

    fig.update_layout(
        hovermode='x unified',
        plot_bgcolor='white',
        height=400
    )

    return fig

def plot_top_teams_comparison(ratings_df, top_n=10):
    """Create horizontal bar chart of top teams"""
    top_teams = ratings_df.head(top_n)

    fig = go.Figure(go.Bar(
        x=top_teams['elo'],
        y=top_teams['team'],
        orientation='h',
        marker=dict(
            color=top_teams['elo'],
            colorscale='RdYlGn',
            showscale=True
        )
    ))

    fig.update_layout(
        title=f'Top {top_n} Teams by Current ELO Rating',
        xaxis_title='ELO Rating',
        yaxis_title='Team',
        height=500,
        yaxis={'categoryorder': 'total ascending'}
    )

    return fig

def main():
    # Header
    st.markdown('<p class="main-header">🏈 FiveThirtyEight ELO Sports Dashboard 🏀</p>',
                unsafe_allow_html=True)

    st.markdown("""
    This dashboard displays live ELO ratings and predictions from FiveThirtyEight's sports models.
    ELO ratings measure team strength and are updated after each game.
    """)

    # Sidebar
    st.sidebar.title("⚙️ Dashboard Settings")
    sport = st.sidebar.radio("Select Sport", ["NFL", "NBA"])

    # Load data based on selection
    with st.spinner(f"Loading {sport} data..."):
        if sport == "NFL":
            df = fetch_nfl_data()
        else:
            df = load_nba_data()

    if df is None:
        st.error("Failed to load data. Please check your connection and try again.")
        return

    # Display data info
    st.sidebar.markdown("---")
    st.sidebar.markdown("### 📊 Dataset Info")
    st.sidebar.metric("Total Games", f"{len(df):,}")

    if sport == "NFL":
        date_col = 'date'
        st.sidebar.metric("Date Range",
                         f"{df[date_col].min().year} - {df[date_col].max().year}")
    else:
        date_col = 'date_game'
        st.sidebar.metric("Date Range",
                         f"{df[date_col].min().year} - {df[date_col].max().year}")

    # Main content
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 🏆 Current ELO Rankings")
        current_ratings = get_current_elo_ratings(df, sport)

        # Display top 10 as table
        st.dataframe(
            current_ratings.head(10).reset_index(drop=True),
            column_config={
                "team": st.column_config.TextColumn("Team", width="medium"),
                "elo": st.column_config.NumberColumn("ELO Rating", format="%.1f")
            },
            hide_index=True,
            use_container_width=True
        )

    with col2:
        st.markdown("### 📈 Rating Distribution")
        top_n = st.slider("Number of top teams to display", 5, 20, 10)
        fig_comparison = plot_top_teams_comparison(current_ratings, top_n)
        st.plotly_chart(fig_comparison, use_container_width=True)

    # Team analysis section
    st.markdown("---")
    st.markdown("### 🔍 Team Analysis")

    teams = sorted(current_ratings['team'].unique())
    selected_team = st.selectbox("Select a team to analyze:", teams)

    if selected_team:
        # Display team stats
        team_rating = current_ratings[current_ratings['team'] == selected_team]['elo'].values[0]
        team_rank = current_ratings[current_ratings['team'] == selected_team].index[0] + 1

        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Current ELO Rating", f"{team_rating:.1f}")
        with col2:
            st.metric("Current Rank", f"#{team_rank}")
        with col3:
            percentile = (1 - (team_rank / len(current_ratings))) * 100
            st.metric("Percentile", f"{percentile:.1f}%")

        # Plot team history
        fig_history = plot_team_elo_history(df, selected_team, sport)
        st.plotly_chart(fig_history, use_container_width=True)

        # Recent games
        st.markdown(f"#### Recent Games for {selected_team}")

        if sport == "NFL":
            recent = df[(df['team1'] == selected_team) | (df['team2'] == selected_team)].tail(10)

            recent_display = recent.copy()
            recent_display['opponent'] = recent_display.apply(
                lambda row: row['team2'] if row['team1'] == selected_team else row['team1'],
                axis=1
            )
            recent_display['result'] = recent_display.apply(
                lambda row: 'W' if (row['score1'] > row['score2'] and row['team1'] == selected_team) or
                                   (row['score2'] > row['score1'] and row['team2'] == selected_team) else 'L',
                axis=1
            )

            display_cols = ['date', 'opponent', 'result']
            if all(col in recent_display.columns for col in display_cols):
                st.dataframe(
                    recent_display[display_cols].tail(5),
                    hide_index=True,
                    use_container_width=True
                )
        else:
            recent = df[df['team_id'] == selected_team].tail(10)
            st.dataframe(
                recent[['date_game', 'opp_id', 'pts', 'opp_pts', 'game_result']].tail(5),
                hide_index=True,
                use_container_width=True
            )

    # Footer
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; color: #666;'>
        <p>Data source: <a href='https://fivethirtyeight.com' target='_blank'>FiveThirtyEight</a> |
        Dashboard built with Streamlit |
        <a href='https://github.com/fivethirtyeight/data' target='_blank'>View on GitHub</a></p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
