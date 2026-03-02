# Football Data Analysis

Exploratory Data Analysis (EDA) on Football player and match data using Python.

## Project Overview

This project analyzes football player statistics and match data to uncover patterns in player performance, team strength, goal-scoring trends, and home vs away advantage. The goal is to derive actionable business intelligence insights using data cleaning, statistical analysis, and data visualization techniques.

## Tools & Technologies

| Tool | Purpose |
|------|---------|
| Python | Core programming language |
| Pandas | Data cleaning, wrangling & ETL |
| Matplotlib | Data visualization |
| Google Colab | Development platform |

## Dataset

| File | Description |
|------|-------------|
| `players.csv` | Player stats - name, club, position, overall rating, goals |
| `matches.csv` | Match data - teams, league, home goals, away goals |

**Source:** Kaggle - European Football Database
https://www.kaggle.com/datasets/hugomathien/soccer

Download the dataset from Kaggle and place players.csv and matches.csv in the project folder before running.

## Analysis Performed

- Data Cleaning - Handled missing values, filled numeric nulls with median, dropped incomplete rows
- Data Wrangling - Classified players by position group, derived new columns for analysis
- Statistical Analysis - Player ratings, goal counts, home/away win percentages
- ETL Pipeline - Extracted CSV data, transformed and aggregated, loaded into visualizations
- Data Visualization - 6 charts covering players, clubs, positions, leagues, and match results
- Business Intelligence - Key insights summarized from the data

## Key Insights

1. Top Rated Players - Elite players rated 90+ are concentrated in top European clubs
2. Goal Scoring Leaders - Forwards dominate the top scorers list across leagues
3. Position Ratings - Forwards and Midfielders tend to have higher overall ratings
4. Home Advantage - Home teams win approximately 45-50% of all matches
5. Best Clubs - Real Madrid, Barcelona, and Bayern Munich lead in average player ratings
6. Goals per League - Bundesliga and Premier League average the most goals per match

## How to Run

### Option 1: Google Colab (Recommended)
1. Upload football_analysis.py, players.csv, and matches.csv to Colab
2. Run all cells

### Option 2: Local Machine
1. git clone https://github.com/shivanshverma28/football-data-analysis.git
2. cd football-data-analysis
3. pip install pandas matplotlib
4. python football_analysis.py

## Project Structure

football-data-analysis/
- football_analysis.py
- players.csv
- matches.csv
- football_analysis_results.png
- README.md

## Author

Shivansh Verma
LinkedIn: linkedin.com/in/shivanshverma28

If you found this project helpful, please give it a star!
