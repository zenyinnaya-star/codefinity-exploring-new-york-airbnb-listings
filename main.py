import pandas as pd

df = pd.read_csv("airbnb.csv")

# 1. Remove any column that contains missing values
df_clean_cols = df.dropna(axis=1)

# 2. Drop all rows that contain one or more missing entries
df_clean = df_clean_cols.dropna()

# 3. Filter for listings priced under $1000
df_filtered = df_clean[df_clean['price'] < 1000]

# 4. Select only the room_type and price columns
result = df_filtered[['room_type', 'price']]

# Display the resulting DataFrame
print(result)