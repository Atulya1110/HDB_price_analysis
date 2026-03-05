import pandas as pd
import os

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

# Convert resale_price to numeric
data['resale_price'] = pd.to_numeric(data['resale_price'], errors='coerce')

print("\nBasic statistics:")
print(data['resale_price'].describe())

# Average price over time (yearly)
data['year'] = data['month'].dt.year
yearly_avg = data.groupby('year')['resale_price'].mean()
print("\nYearly average prices:")
print(yearly_avg.head(10))  # First 10 years

# Price by flat type
flat_type_avg = data.groupby('flat_type')['resale_price'].mean().sort_values()
print("\nAverage price by flat type:")
print(flat_type_avg)

# Top 10 towns by average price
town_avg = data.groupby('town')['resale_price'].mean().sort_values(ascending=False).head(10)
print("\nTop 10 towns by average price:")
print(town_avg)