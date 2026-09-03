import pandas as pd

df = pd.read_csv("movie_ratings.csv")

print("Movie Dataset:")
print(df)

print("\nFirst 10 Records:")
print(df.head(10))

print("\nNumber of Movies:")
print(len(df))

print("\nColumn Names:")
print(df.columns)

print("\nAverage Rating:")
print(df["Rating"].mean())

print("\nAverage Votes:")
print(df["Votes"].mean())
print("Amruta Ashok Lotale S097")
