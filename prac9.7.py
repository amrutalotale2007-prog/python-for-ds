import pandas as pd

df = pd.read_csv("movie_ratings.csv")

print("Average Rating:", df["Rating"].mean())
print("Maximum Rating:", df["Rating"].max())
print("Minimum Rating:", df["Rating"].min())
print("Median Rating:", df["Rating"].median())
print("Standard Deviation of Rating:", df["Rating"].std())
print("Average Votes:", df["Votes"].mean())
print("Total Number of Movies:", df["Movie"].count())
print("Movies rated above 8.5:", (df["Rating"] > 8.5).sum())
print("Amruta Ashok Lotale S097")
