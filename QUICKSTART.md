# 🚀 Quick Start Guide - Sports Dashboard

Get your FiveThirtyEight ELO Sports Dashboard running in 3 steps!

## Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

This installs:
- `streamlit` - Web dashboard framework
- `pandas` - Data manipulation
- `plotly` - Interactive charts
- `requests` - API data fetching

## Step 2: Run the Dashboard

```bash
streamlit run sports_dashboard.py
```

The dashboard will automatically open in your browser at `http://localhost:8501`

## Step 3: Explore!

### In the Dashboard:

1. **Choose a Sport** (Sidebar)
   - Click NFL or NBA radio button
   - Data loads automatically

2. **View Rankings** (Left Column)
   - See top 10 teams by ELO rating
   - Ratings update based on recent games

3. **Compare Teams** (Right Column)
   - Adjust slider to show 5-20 teams
   - Color-coded bars show relative strength

4. **Analyze Individual Teams**
   - Select team from dropdown
   - View current rating, rank, and percentile
   - See historical ELO trends
   - Check recent game results

## What You're Looking At

### ELO Ratings Explained
- **1500**: Average team (baseline)
- **1600+**: Elite teams
- **1400-**: Struggling teams

Higher numbers = stronger team

### Current Data Available
- ✅ **NBA**: Full historical data (1947-2015) - 126,314 games
- ⚠️ **NFL**: API access may require internet connection

## Troubleshooting

**Dashboard won't start?**
```bash
# Check if streamlit is installed
streamlit --version

# Reinstall if needed
pip install --upgrade streamlit
```

**"Module not found" error?**
```bash
# Make sure you're in the right directory
cd /path/to/data

# Reinstall requirements
pip install -r requirements.txt
```

**NBA data not loading?**
Make sure you're in the repository root directory where `nba-elo/` folder exists.

## Next Steps

- Read the full documentation: `DASHBOARD_README.md`
- Customize the dashboard (colors, teams shown, etc.)
- Deploy to Streamlit Cloud for public access

## Example Usage

### Finding the Best Team
1. Load NBA data
2. Look at the "Current ELO Rankings" table
3. Top team = highest ELO rating

### Tracking Your Favorite Team
1. Select your team from dropdown
2. Check their current rank and rating
3. Scroll down to see ELO history chart
4. Analyze trends (going up or down?)

### Comparing Rivals
1. Check team A's ELO rating
2. Switch to team B in dropdown
3. Compare their current ratings and trends
4. Higher ELO = predicted favorite in matchup

## Quick Demo

```bash
# Run the dashboard
streamlit run sports_dashboard.py

# In browser:
# 1. Select "NBA"
# 2. Choose "GSW" (Golden State Warriors) from dropdown
# 3. Watch their dominant 2015 season ELO trend!
```

## Data Update Schedule

- **NBA**: Historical data (already complete)
- **NFL**: Live updates (if API accessible)

To refresh data:
- NFL: Data refreshes automatically every hour
- NBA: Reload page or restart dashboard

---

**Need help?** Check `DASHBOARD_README.md` for detailed documentation!

**Want to customize?** The code is fully commented and easy to modify!
