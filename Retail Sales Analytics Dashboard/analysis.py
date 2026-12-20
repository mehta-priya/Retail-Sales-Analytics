import pandas as pd

# Load Dataset
df = pd.read_csv("retail_sales.csv")

# Remove duplicate records
df.drop_duplicates(inplace=True)

# Remove missing values (if any)
df.dropna(inplace=True)

# Create Revenue column
df["Revenue"] = df["Price"] * df["Units_Sold"]

# Convert Sale_Date to datetime
df["Sale_Date"] = pd.to_datetime(df["Sale_Date"])

# Save cleaned dataset
df.to_csv("cleaned_retail_sales.csv", index=False)

print("Cleaned dataset created successfully!")