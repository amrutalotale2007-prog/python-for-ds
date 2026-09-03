import pandas as pd

df = pd.read_csv("movie_ratings.csv")

print("Complete Dataset:")
print(df)

print("\nFirst 5 Records:")
print(df.head())

print("\nLast 5 Records:")
print(df.tail())

print("\nShape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)

print("\nDataset Information:")
df.info()

print("\nStatistical Information:")
print(df.describe())
print("Amruta Ashok Lotale")
