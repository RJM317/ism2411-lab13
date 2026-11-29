# Reflection Questions:
# 1.) A Boolean keeps the rows that meet a certain condition, like only returning rows when the reigon being asked for is South.
# 2.) df["revenue"] returns a single column while df[["revenue]] returns a data frame or a table containing one column.
# 3.) Because pandas automates the data with code so it is faster, repeatable, and is so much easier to use when working with large data sets rather than doing things manually.

# --- Exercise 1 ---
import pandas as pd

df = pd.read_csv("data/retail_sales.csv")

print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

# --- Exercise 2 ---
south = df[df['region'] == 'South']

print(len(south))
print(south.head())

# --- Exercise 3 ---
print(
    df.sort_values("revenue", ascending=False).head(5)
)

# --- Exercise 4 ---
big_south = df[
    (df["region"] == "South")
    & (df["revenue"] > 1000)
]

print(len(big_south))
print(big_south.head())

# --- Exercise 5 ---
df["per_unit"] = df["revenue"] / df["quantity"]

print(df.head())

print(df["per_unit"].mean())

# --- Exercise 6 ---
print(df["region"].unique())

print(df["region"].value_counts())

# --- Exercise 7 ---
subset = df[["region", "product", "revenue"]]

print(subset.shape)

# --- Exercise 8 ---
df.to_csv("data/explored.csv", index=False)

print("explored.csv saved successfully")
