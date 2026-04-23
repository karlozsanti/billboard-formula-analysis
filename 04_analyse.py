import pandas as pd
import sqlite3

conn = sqlite3.connect('output/billboard_analysis.db')

df = pd.read_sql("SELECT * FROM formula_comparison", conn)
conn.close()

print("Top 10 Artists who gained most units under new formula ")
top_gainers = df.groupby('artist_names')['units_difference'].sum().sort_values(ascending=False).head(10)
print(top_gainers)

print(" Average Streams Before VS After Formula Change")
avg_streams = df.groupby('period')['streams'].mean().round(0)
print(avg_streams)

print(" Top 10 songs By Units Under New Formula")
top_songs = df[['artist_names', 'track_name', 'period', 'units_new_formula']].sort_values(by='units_new_formula', ascending=False).head(10)

print(top_songs)

print(" Top 10 songs by units under old formula")
top_songs_old = df[['artist_names', 'track_name', 'period', 'units_old_formula']].sort_values(by='units_old_formula', ascending=False).head(10)
print(top_songs_old)

# Save insights to CSV for Power BI
top_gainers.to_csv('data/processed/top_gainers.csv')
avg_streams.to_csv('data/processed/avg_streams.csv')
df.to_csv('data/processed/full_analysis.csv', index=False)

print("\n Analysis complete! Files saved to data/processed/")