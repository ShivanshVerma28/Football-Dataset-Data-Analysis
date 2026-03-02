# ============================================================
# Football Data Analysis - Exploratory Data Analysis (EDA)
# Author: Shivansh Verma
# Tools: Python, Pandas, Matplotlib
# Platform: Google Colab / Jupyter Notebook
# Dataset: European Football / FIFA Player Stats
# ============================================================

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import warnings
warnings.filterwarnings('ignore')

# ── 1. LOAD DATA ─────────────────────────────────────────────
print("Loading Football dataset...")
players = pd.read_csv('players.csv')
matches = pd.read_csv('matches.csv')

print(f"Players dataset: {players.shape[0]} rows, {players.shape[1]} columns")
print(f"Matches dataset: {matches.shape[0]} rows, {matches.shape[1]} columns")

# ── 2. DATA CLEANING & WRANGLING ─────────────────────────────
print("\n--- Data Cleaning ---")

# Check missing values
print("Missing values in players:\n", players.isnull().sum()[players.isnull().sum() > 0])

# Fill missing numeric values with median
numeric_cols = players.select_dtypes(include='number').columns
players[numeric_cols] = players[numeric_cols].fillna(players[numeric_cols].median())

# Drop rows with missing team or player name
players.dropna(subset=['name', 'club'], inplace=True)
matches.dropna(subset=['home_team', 'away_team'], inplace=True)

# Classify players into position groups
def classify_position(pos):
    if pd.isna(pos):
        return 'Unknown'
    pos = str(pos).upper()
    if any(x in pos for x in ['GK', 'GKP']):
        return 'Goalkeeper'
    elif any(x in pos for x in ['CB', 'LB', 'RB', 'WB', 'DEF']):
        return 'Defender'
    elif any(x in pos for x in ['CM', 'CDM', 'CAM', 'LM', 'RM', 'MID']):
        return 'Midfielder'
    else:
        return 'Forward'

players['position_group'] = players['position'].apply(classify_position)

print("Data cleaning complete.")

# ── 3. STATISTICAL ANALYSIS ──────────────────────────────────

# 3.1 Top Players by Overall Rating
top_rated = players.nlargest(10, 'overall_rating')[['name', 'club', 'overall_rating']]

# 3.2 Top Goal Scorers
top_scorers = players.nlargest(10, 'goals')[['name', 'club', 'goals']]

# 3.3 Average Rating by Position
avg_rating_by_position = players.groupby('position_group')['overall_rating'].mean().sort_values(ascending=False)

# 3.4 Top Clubs by Average Player Rating
top_clubs = (players.groupby('club')['overall_rating']
             .mean()
             .sort_values(ascending=False)
             .head(10))

# 3.5 Goals per Match Analysis
matches['total_goals'] = matches['home_goals'] + matches['away_goals']
avg_goals_per_league = matches.groupby('league')['total_goals'].mean().sort_values(ascending=False).head(10)

# 3.6 Home vs Away Wins
home_wins = (matches['home_goals'] > matches['away_goals']).sum()
away_wins = (matches['away_goals'] > matches['home_goals']).sum()
draws = (matches['home_goals'] == matches['away_goals']).sum()

print(f"\nHome Wins: {home_wins} | Away Wins: {away_wins} | Draws: {draws}")
home_advantage_pct = home_wins / len(matches) * 100
print(f"Home advantage: {home_advantage_pct:.1f}% of matches won by home team")

# ── 4. DATA VISUALIZATION ────────────────────────────────────
fig, axes = plt.subplots(3, 2, figsize=(16, 18))
fig.suptitle('Football Data Analysis', fontsize=20, fontweight='bold', y=1.01)

# Plot 1: Top Rated Players
axes[0, 0].barh(top_rated['name'][::-1], top_rated['overall_rating'][::-1],
                color='#1f77b4', edgecolor='black')
axes[0, 0].set_title('Top 10 Players by Overall Rating', fontsize=13, fontweight='bold')
axes[0, 0].set_xlabel('Overall Rating')
axes[0, 0].set_xlim(85, 100)
for i, v in enumerate(top_rated['overall_rating'].values[::-1]):
    axes[0, 0].text(v + 0.1, i, str(round(v, 1)), va='center', fontsize=9)

# Plot 2: Top Goal Scorers
axes[0, 1].barh(top_scorers['name'][::-1], top_scorers['goals'][::-1],
                color='#ff7f0e', edgecolor='black')
axes[0, 1].set_title('Top 10 Goal Scorers', fontsize=13, fontweight='bold')
axes[0, 1].set_xlabel('Total Goals')
for i, v in enumerate(top_scorers['goals'].values[::-1]):
    axes[0, 1].text(v + 0.3, i, str(int(v)), va='center', fontsize=9)

# Plot 3: Average Rating by Position
colors = ['#2ca02c', '#1f77b4', '#ff7f0e', '#9467bd']
axes[1, 0].bar(avg_rating_by_position.index, avg_rating_by_position.values,
               color=colors[:len(avg_rating_by_position)], edgecolor='black')
axes[1, 0].set_title('Average Rating by Position', fontsize=13, fontweight='bold')
axes[1, 0].set_ylabel('Average Rating')
axes[1, 0].set_ylim(60, 80)
for i, v in enumerate(avg_rating_by_position.values):
    axes[1, 0].text(i, v + 0.2, f'{v:.1f}', ha='center', fontsize=10)

# Plot 4: Home vs Away vs Draw
result_labels = ['Home Wins', 'Away Wins', 'Draws']
result_values = [home_wins, away_wins, draws]
axes[1, 1].pie(result_values, labels=result_labels, autopct='%1.1f%%',
               colors=['#2ca02c', '#d62728', '#7f7f7f'], startangle=90,
               wedgeprops={'edgecolor': 'black'})
axes[1, 1].set_title('Home vs Away vs Draw Results', fontsize=13, fontweight='bold')

# Plot 5: Top Clubs by Average Rating
axes[2, 0].barh(top_clubs.index[::-1], top_clubs.values[::-1],
                color='#8c564b', edgecolor='black')
axes[2, 0].set_title('Top 10 Clubs by Avg Player Rating', fontsize=13, fontweight='bold')
axes[2, 0].set_xlabel('Average Rating')
for i, v in enumerate(top_clubs.values[::-1]):
    axes[2, 0].text(v + 0.1, i, f'{v:.1f}', va='center', fontsize=9)

# Plot 6: Avg Goals per League
axes[2, 1].barh(avg_goals_per_league.index[::-1], avg_goals_per_league.values[::-1],
                color='#e377c2', edgecolor='black')
axes[2, 1].set_title('Average Goals per Match by League', fontsize=13, fontweight='bold')
axes[2, 1].set_xlabel('Average Goals')
axes[2, 1].tick_params(axis='y', labelsize=8)
for i, v in enumerate(avg_goals_per_league.values[::-1]):
    axes[2, 1].text(v + 0.02, i, f'{v:.2f}', va='center', fontsize=9)

plt.tight_layout()
plt.savefig('football_analysis_results.png', dpi=150, bbox_inches='tight')
plt.show()
print("\nAnalysis complete! Chart saved as football_analysis_results.png")

# ── 5. BUSINESS INTELLIGENCE SUMMARY ─────────────────────────
print("\n========== KEY INSIGHTS ==========")
print(f"1. Top rated player: {top_rated.iloc[0]['name']} ({top_rated.iloc[0]['overall_rating']})")
print(f"2. Top goal scorer: {top_scorers.iloc[0]['name']} with {int(top_scorers.iloc[0]['goals'])} goals")
print(f"3. Best club by avg rating: {top_clubs.index[0]} ({top_clubs.values[0]:.1f})")
print(f"4. Home advantage: {home_advantage_pct:.1f}% of matches won by home team")
print(f"5. Total players analyzed: {len(players)}")
print(f"6. Total matches analyzed: {len(matches)}")
print("===================================")
