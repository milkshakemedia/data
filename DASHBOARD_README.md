# 🏈 FiveThirtyEight ELO Sports Dashboard

A live, interactive dashboard displaying NFL and NBA team ratings and predictions using FiveThirtyEight's ELO rating system.

## Features

### 📊 Real-Time Data
- **NFL**: Fetches live data from FiveThirtyEight's NFL API
- **NBA**: Uses comprehensive historical data from the repository

### 📈 Visualizations
- **Current Rankings**: View top teams by ELO rating
- **Team History**: Interactive charts showing ELO rating trends over time
- **Comparative Analysis**: Horizontal bar charts comparing team strengths
- **Recent Games**: Track recent performance and results

### 🎯 Interactive Features
- Switch between NFL and NBA data
- Select any team for detailed analysis
- Adjust number of teams displayed in rankings
- Responsive design that works on all screen sizes

## Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Setup

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the dashboard:**
   ```bash
   streamlit run sports_dashboard.py
   ```

3. **Open in browser:**
   The dashboard will automatically open at `http://localhost:8501`

## Usage

### Navigation

**Sport Selection** (Sidebar)
- Choose between NFL and NBA using the radio buttons
- Data loads automatically when switching sports

**Team Rankings**
- View current ELO rankings in the left column
- Adjust the slider to show more/fewer teams in the comparison chart

**Team Analysis**
- Select a team from the dropdown menu
- View:
  - Current ELO rating and rank
  - Percentile ranking
  - Historical ELO trends
  - Recent game results

### Understanding ELO Ratings

**What is ELO?**
ELO ratings are a measure of team strength that updates after each game:
- **1500**: Average team strength (starting point)
- **Higher ratings**: Stronger teams (elite teams often above 1600)
- **Lower ratings**: Weaker teams (struggling teams often below 1400)

**How it works:**
- Teams gain ELO points for wins, lose points for losses
- Upsets (weak team beats strong team) cause larger rating swings
- Home field advantage is factored into predictions

## Data Sources

### NFL Data
- **Source**: https://projects.fivethirtyeight.com/nfl-api/nfl_elo.csv
- **Coverage**: Game-by-game ratings back to 1920
- **Update Frequency**: Updates after each game
- **Fields**: Teams, scores, ELO ratings (pre/post game), predictions

### NBA Data
- **Source**: Local file `nba-elo/nbaallelo.csv`
- **Coverage**: Complete NBA history from 1946
- **Fields**: Team IDs, points, ELO ratings, game location, results

## Technical Details

### Architecture

**Framework**: Streamlit
- Chosen for rapid development and built-in interactivity
- Handles state management automatically
- Easy deployment options

**Data Caching**
- NFL data cached for 1 hour (`@st.cache_data(ttl=3600)`)
- NBA data cached indefinitely (static file)
- Improves performance and reduces API calls

**Visualization Library**: Plotly
- Interactive charts with hover details
- Responsive design
- Multiple chart types (line, bar, scatter)

### File Structure
```
├── sports_dashboard.py      # Main dashboard application
├── requirements.txt         # Python dependencies
├── DASHBOARD_README.md      # This file
├── nfl-elo/                 # NFL data directory
└── nba-elo/                 # NBA data directory
    └── nbaallelo.csv        # NBA historical data
```

## Customization

### Adding More Sports
To add MLB or other sports:
1. Add data fetching function
2. Update `get_current_elo_ratings()` to handle new format
3. Add sport option to sidebar radio button

### Changing Refresh Rate
Modify the cache TTL in the `@st.cache_data` decorator:
```python
@st.cache_data(ttl=1800)  # 30 minutes instead of 1 hour
```

### Styling
Customize colors and layout in the CSS section:
```python
st.markdown("""
    <style>
    .main-header {
        color: #YOUR_COLOR;
    }
    </style>
""", unsafe_allow_html=True)
```

## Troubleshooting

### "Failed to load data" Error
- **NFL**: Check internet connection (requires API access)
- **NBA**: Ensure `nba-elo/nbaallelo.csv` exists in the same directory
- Check file permissions

### Slow Performance
- Reduce the date range analyzed
- Decrease number of teams displayed
- Clear Streamlit cache: `streamlit cache clear`

### Charts Not Displaying
- Ensure Plotly is installed: `pip install plotly`
- Check browser console for JavaScript errors
- Try a different browser (Chrome/Firefox recommended)

## Deployment Options

### Streamlit Cloud (Free)
1. Push code to GitHub
2. Visit https://streamlit.io/cloud
3. Connect repository and deploy

### Docker
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["streamlit", "run", "sports_dashboard.py", "--server.port=8501"]
```

### Local Network
```bash
streamlit run sports_dashboard.py --server.address 0.0.0.0
```

## Future Enhancements

Potential features to add:
- [ ] Playoff probability calculations
- [ ] Head-to-head team comparisons
- [ ] Prediction accuracy tracking
- [ ] Export data to CSV
- [ ] Mobile app version
- [ ] MLB data integration (when API available)
- [ ] Historical "what-if" scenarios
- [ ] Team strength schedules

## Data Attribution

All data sourced from FiveThirtyEight:
- Website: https://fivethirtyeight.com
- GitHub: https://github.com/fivethirtyeight/data
- License: Creative Commons Attribution 4.0 International License

Please provide attribution when using this data or dashboard.

## License

This dashboard code is released under the MIT License. The underlying data is licensed under CC-BY 4.0 by FiveThirtyEight.

## Support

For issues or questions:
- Check FiveThirtyEight's data repository: https://github.com/fivethirtyeight/data
- Streamlit documentation: https://docs.streamlit.io
- Open an issue on GitHub

---

**Built with ❤️ using FiveThirtyEight data and Streamlit**
