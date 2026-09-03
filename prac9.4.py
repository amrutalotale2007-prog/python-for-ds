import pandas as pd

df = pd.read_csv("movie_ratings.csv")

print("Rating in Ascending Order:")
print(df.sort_values("Rating"))

print("\nRating in Descending Order:")
print(df.sort_values("Rating", ascending=False))

print("\nVotes in Descending Order:")
print(df.sort_values("Votes", ascending=False))

print("\nTop 5 Movies:")
print(df.sort_values("Rating", ascending=False).head(5))

print("\nBottom 3 Movies:")
print(df.sort_values("Rating").head(3))
print("Amruta Ashok Lotale S097")

