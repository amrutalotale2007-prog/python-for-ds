import pandas as pd

df = pd.read_csv("movie_ratings.csv")

print("Missing Values:")
print(df.isnull())

print("\nCount of Missing Values:")
print(df.isnull().sum())

df["Rating"] = df["Rating"].fillna(df["Rating"].mean())

df["Votes"] = df["Votes"].fillna(df["Votes"].mean())

print("\nCleaned Dataset:")
print(df)
print("Amruta Ashok Lotale S097")
