import pandas as pd 

# Load CSV into a DataFrame
filepath = "sp500_10y.csv"
spy_df = pd.read_csv(filepath)

# Display first 5 rows
print(spy_df.head())
