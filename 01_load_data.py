
import pandas as pd

billboard = pd.read_csv('data/raw/global200.csv')

Spotify_before = pd.read_csv('data/raw/regional-global-weekly-2026-01-08.csv')

Spotify_after = pd.read_csv('data/raw/regional-global-weekly-2026-01-29.csv')

Spotify_kaggle = pd.read_csv('data/raw/charts.csv')


print("=== BILLBOARD 200 ===")
print(billboard.head(3))
print("\nShape:", billboard.shape)

print("=== Spotify Before Formula Change ===")
print(Spotify_before.head(3))
print("\nShape:", Spotify_before.shape )

print("=== Spotify After Formula Change ===")
print(Spotify_after.head(3))
print("\nShape:", Spotify_after.shape )

print("=== Spotify KAGGLE===")
print(Spotify_kaggle.head(3))
print("\nShape:", Spotify_kaggle.shape )