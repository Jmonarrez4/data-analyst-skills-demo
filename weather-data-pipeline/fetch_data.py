# fetch_data.py - collects JSON files (simulated API responses) and writes a combined CSV
import glob, json, csv, os

files = glob.glob('weather_*.json')
out = 'weather_combined.csv'
with open(out, 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['city','timestamp','temp_c','humidity','wind_kph'])
    for f in files:
        with open(f) as fh:
            data = json.load(fh)
            writer.writerow([data.get('city'), data.get('timestamp'), data.get('temp_c'), data.get('humidity'), data.get('wind_kph')])
print('Wrote', out)
