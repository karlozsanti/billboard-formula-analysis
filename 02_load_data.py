import pandas as pd
 
spotify_before = pd.read_csv('data/raw/regional-global-weekly-2026-01-08.csv')
spotify_after = pd.read_csv('data/raw/regional-global-weekly-2026-01-29.csv')

spotify_before['period'] = 'before'
spotify_after['period'] = 'after'

df = pd.concat([spotify_before, spotify_after], ignore_index=True)

# keep only this columns
df = df[['period', 'artist_names', 'track_name', 'streams', 'rank']]

# Formula
OLD_AD_SUPPORTED = 3750  # Streams needed for 1 unit
NEW_AD_SUPPORTED = 2500  # streams needed for 1 unit

# Calculate album units under both formulas
df['units_old_formula'] = df['streams']/ OLD_AD_SUPPORTED
df['units_new_formula'] = df['streams']/ NEW_AD_SUPPORTED

#  How much changes in Units
df['units_difference'] = df['units_new_formula'] - df['units_old_formula']
df['percentage_increase'] = ((df['units_new_formula'] - df['units_old_formula']) / df['units_old_formula'] * 100).round(2)


df['units_old_formula'] = df['units_old_formula'].round(2)
df['units_new_formula'] = df['units_new_formula'].round(2)
df['units_difference'] = df['units_difference'].round(2)

print(df.head(10))
print("\nShape:", df.shape)

df.to_csv('data/processed/formula_comparison.csv', index=False)
print("\n Saved to Formula comparison file")