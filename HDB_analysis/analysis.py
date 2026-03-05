import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Set style for plots
sns.set_style("whitegrid")

# List of CSV files
files = [
    'Resale Flat Prices (Based on Approval Date), 1990 - 1999.csv',
    'Resale Flat Prices (Based on Approval Date), 2000 - Feb 2012.csv',
    'Resale Flat Prices (Based on Registration Date), From Mar 2012 to Dec 2014.csv',
    'Resale Flat Prices (Based on Registration Date), From Jan 2015 to Dec 2016.csv',
    'Resale flat prices based on registration date from Jan-2017 onwards.csv'
]

# Load all data
dfs = []
for file in files:
    if os.path.exists(file):
        df = pd.read_csv(file)
        dfs.append(df)
        print(f"Loaded {file}: {len(df)} rows")
    else:
        print(f"File not found: {file}")

# Combine all dataframes
data = pd.concat(dfs, ignore_index=True)
print(f"Total rows: {len(data)}")

# Convert month to datetime
data['month'] = pd.to_datetime(data['month'], format='%Y-%m')

# Convert resale_price to numeric (in case it's string)
data['resale_price'] = pd.to_numeric(data['resale_price'], errors='coerce')

# Basic info
print("\nData info:")
print(data.info())

print("\nBasic statistics:")
print(data.describe())

# Average price over time
print("Computing monthly averages...")
monthly_avg = data.groupby('month')['resale_price'].mean()

print("Creating trend plot...")
plt.figure(figsize=(12, 6))
monthly_avg.plot()
plt.title('Average HDB Resale Price Over Time')
plt.xlabel('Year')
plt.ylabel('Average Price (SGD)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('price_trend.png')
print("Saved price_trend.png")

# Price by flat type
print("Computing flat type averages...")
flat_type_avg = data.groupby('flat_type')['resale_price'].mean().sort_values()

print("Creating flat type plot...")
plt.figure(figsize=(10, 6))
flat_type_avg.plot(kind='bar')
plt.title('Average Price by Flat Type')
plt.xlabel('Flat Type')
plt.ylabel('Average Price (SGD)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('price_by_type.png')
print("Saved price_by_type.png")

# Price by town (top 10)
print("Computing town averages...")
town_avg = data.groupby('town')['resale_price'].mean().sort_values(ascending=False).head(10)

print("Creating town plot...")
plt.figure(figsize=(12, 6))
town_avg.plot(kind='bar')
plt.title('Top 10 Towns by Average Resale Price')
plt.xlabel('Town')
plt.ylabel('Average Price (SGD)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('price_by_town.png')
print("Saved price_by_town.png")

print("\nAnalysis complete. Plots saved as PNG files.")

print("\nAnalysis complete. Plots saved as PNG files.")