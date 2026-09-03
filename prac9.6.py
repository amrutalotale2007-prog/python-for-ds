import pandas as pd

df = pd.read_csv("movie_ratings.csv")

df["Success"] = df["Rating"].apply(
    lambda x: "Hit" if x >= 8.0 else "Average"
)

def calculate_tier(rating):
    if rating >= 8.8:
        return "Blockbuster"
    elif rating >= 8.4:
        return "Super Hit"
    elif rating >= 8.0:
        return "Hit"
    else:
        return "Average"

df["Tier"] = df["Rating"].apply(calculate_tier)

print(df)
print("Amruta Ashok Lotale S097")

