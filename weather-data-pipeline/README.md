# Real-Time Weather Data Pipeline (Sample)

**Overview**: This pipeline simulates ingestion of JSON API responses, transformation, and analysis.

**Files**:
- `weather_*.json` — sample API responses
- `fetch_data.py` — collects JSON files into `weather_combined.csv`
- `transform.py` — normalizes and enriches data into `weather_transformed.csv`
- `analyze.py` — computes simple metrics and writes `weather_summary.json`

**How to run**:
```bash
python fetch_data.py
python transform.py
python analyze.py
```

**Skills demonstrated**: JSON handling, ETL, feature engineering, automation scripting.
