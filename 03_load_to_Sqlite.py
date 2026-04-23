import pandas as pd
import sqlite3

df = pd.read_csv('data/processed/formula_comparison.csv')

conn = sqlite3.connect('output/billboard_analysis.db')

df.to_sql('formula_comparison', conn, if_exists='replace', index=False)

print(" Data loaded into SQLite successfully")
print(f"Total rows inserted: {len(df)}")

verify = pd.read_sql("SELECT * FROM formula_comparison LIMIT 5", conn)
print(verify)