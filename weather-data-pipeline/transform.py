# transform.py - loads combined CSV, normalizes columns and creates useful features
import pandas as pd

df = pd.read_csv('weather_combined.csv', parse_dates=['timestamp'])
print('Loaded rows:', len(df))
df['temp_f'] = df['temp_c'] * 9/5 + 32
df.to_csv('weather_transformed.csv', index=False)
print('Saved weather_transformed.csv')
