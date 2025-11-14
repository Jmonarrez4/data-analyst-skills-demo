# analyze.py - simple analysis (max temp, avg humidity), saves summary to JSON
import pandas as pd, json
df = pd.read_csv('weather_transformed.csv', parse_dates=['timestamp'])
summary = {
    'max_temp_c': df['temp_c'].max(),
    'avg_humidity': df['humidity'].mean(),
    'observations': len(df)
}
with open('weather_summary.json','w') as f:
    json.dump(summary, f)
print('Saved weather_summary.json')
