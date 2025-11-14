# Sales Insights Analysis - runnable script
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("superstore_sample.csv", parse_dates=["OrderDate"])
print("Rows, columns:", df.shape)
# Basic cleaning
df['Sales'] = pd.to_numeric(df['Sales'], errors='coerce')
df['Profit'] = pd.to_numeric(df['Profit'], errors='coerce')
df['Quantity'] = pd.to_numeric(df['Quantity'], errors='coerce')
df['Discount'] = pd.to_numeric(df['Discount'], errors='coerce')

# Summaries
print("\nSales by Category:")
print(df.groupby('Category')['Sales','Profit'].sum())

# Time series sample
df['Month'] = df['OrderDate'].dt.to_period('M').astype(str)
monthly = df.groupby('Month')['Sales'].sum().reset_index()

# Plot (will save to file)
plt.figure(figsize=(6,3))
plt.plot(monthly['Month'], monthly['Sales'], marker='o')
plt.title('Monthly Sales (sample)')
plt.xlabel('Month')
plt.ylabel('Sales')
plt.tight_layout()
plt.savefig('monthly_sales.png')
print('Saved plot to monthly_sales.png')
