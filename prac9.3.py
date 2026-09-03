import pandas as pd

df = pd.read_csv("movie_ratings.csv")

print("Movie and Rating:")
print(df[["Movie", "Rating"]])

print("\nMovies scoring higher than 8.5 Rating:")
print(df[df["Rating"] > 8.5])

print("\nMovies with votes above 200,000:")
print(df[df["Votes"] > 200000])

print("\nEnglish Movies:")
print(df[df["Language"] == "English"])

print("\nSci-Fi Movies:")
print(df[df["Genre"] == "Sci-Fi"])

print("\nMovies satisfying both conditions:")
print(df[(df["Rating"] > 8.0) & (df["Votes"] > 200000)])
print("Amruta Ashok Lotale S097")

