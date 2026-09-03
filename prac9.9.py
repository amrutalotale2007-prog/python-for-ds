import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("movie_ratings.csv")

plt.figure(figsize=(10, 5))
plt.bar(df["Movie"], df["Rating"])
plt.xlabel("Movie Title")
plt.ylabel("Rating")
plt.title("Movie Ratings")
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.show()

plt.figure(figsize=(10, 5))
plt.plot(df["Movie"], df["Rating"], marker="o")
plt.xlabel("Movie Title")
plt.ylabel("Rating")
plt.title("Movie Ratings - Line Chart")
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.show()

plt.figure(figsize=(8, 5))
plt.hist(df["Rating"], bins=5, edgecolor='black')
plt.xlabel("Rating")
plt.ylabel("Number of Movies")
plt.title("Distribution of Movie Ratings")
plt.show()

genre_count = df["Genre"].value_counts()

plt.figure(figsize=(7, 7))
plt.pie(genre_count, labels=genre_count.index, autopct="%1.1f%%")
plt.title("Movies by Genre")
plt.show()
print("Amruta Ashok Lotale S097")
