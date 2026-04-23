# YouTube Out, New Rules In: Winners and Losers of Billboard's 2026 Formula Shift

![alt text](billboard_dashboard-1.png)

## Project Overview
In January 2026, two major things happened in the music 
industry that changed how chart success is measured:

1. **Billboard changed its streaming formula** by reducing the number of streams needed to count as one album unit
2. **YouTube withdrew its data from Billboard** by removing billions of free streams from chart calculations entirely

This project uses real Spotify streaming data to analyse the impact of these changes and  identifying which artists gained the most, how overall streams shifted, and what the data reveals about the future of music charts.

## The Problem I Set Out to Solve
The music industry was asking one question after these changes " who actually won and who lost?" The answer wasn't obvious because two things changed at the same time which are the formula and the data source. I wanted to isolate the impact of each and tell the story through data.

## What I Did — Step by Step

### Step 1 — Data Collection
I collected data from three sources:
- **Billboard 200** historical chart data from Kaggle (653,400 rows going back to 2020)
- **Spotify Weekly Global Top 200** — downloaded directly from charts.spotify.com for two specific weeks:
  - Week of January 8, 2026 (BEFORE the formula change)
  - Week of January 29, 2026 (AFTER the formula change)
- **Spotify Historical Charts** from Kaggle (26 million rows from 2017 to present)

### Step 2 — Building the ETL Pipeline
I built a Python ETL pipeline to process the data:

**Extract** : loaded all CSV files into Pandas dataframes and verified the data was clean and complete

**Transform** : this was the core of the project. I applied both the old and new Billboard formula to every song's stream count:

- Old formula: 3,750 streams = 1 album unit
- New formula: 2,500 streams = 1 album unit

This let me calculate exactly how many more units each artist would earn under the new system compared to the old one.

**Load**:  stored the processed data in a SQLite database for querying and analysis

### Step 3 — Analysis
After transforming the data I ran analysis to answer four key questions:
- Which artists gained the most units under the new formula?
- How did average streams change before vs after the change?
- Which songs performed best under each formula?
- Did older catalogue songs or newer releases dominate?

### Step 4 — Visualisation
Built an interactive Power BI dashboard showing all key findings in one place.

## Key Findings

### Finding 1:  Olivia Dean Was the Biggest Winner
Olivia Dean gained over 22,000 more album units under the new formula than she would have under the old system  more than Taylor Swift, Bad Bunny or Bruno Mars. This is because her streams are consistent and high volume, which the new formula rewards more heavily.

### Finding 2: Streams Actually Increased After YouTube Left
Average streams per song went UP from 11.9 million (before) to 12.5 million (after) YouTube's exit. This was a surprising finding because it suggests that paid streaming platforms like Spotify are now strong enough to stand alone without YouTube's free stream numbers.

### Finding 3: Catalogue Songs Dominate the Charts
Songs like "Every Breath You Take" by The Police and "Ocean Eyes" by Billie Eilish appeared in both weekly charts  proving that on streaming platforms, consistency over time beats new releases. This challenges the traditional music industry assumption that chart success is driven by new music.

## Tech Stack
- **Python**: data extraction and transformation
- **Pandas**: data cleaning and formula calculations
- **SQLite**: local database storage
- **Power BI**: dashboard and visualisation

## Data Sources
- Billboard 200 "Kaggle"
- Spotify Weekly Global Charts "charts.spotify.com" (Before and After Formula Change)
- Spotify Historical Charts "Kaggle"

## Project Structure

    billboard-formula-analysis/
    │
    ├── data/
    │   ├── raw/          # Original downloaded datasets
    │   └── processed/    # Cleaned and transformed data
    │
    ├── output/           # SQLite database and dashboard
    ├── 01_load_data.py   # Extract — load all datasets
    ├── 02_load_data.py   # Transform — apply formula calculations
    ├── 03_load_to_Sqlite.py  # Load — store in SQLite
    ├── 04_analyse.py     # Analyse — generate insights
    └── README.md

## How to Run
1. Clone this repository
2. Install dependencies: pip install pandas sqlite3
3. Run scripts in order:
   python 01_load_data.py
   python 02_load_data.py
   python 03_load_to_Sqlite.py
   python 04_analyse.py
4. Open output/billboard_dashboard.pbix in Power BI Desktop

## Author
Patrick Onyeweke
Aspiring Data Engineer | Python | SQL | Power BI 