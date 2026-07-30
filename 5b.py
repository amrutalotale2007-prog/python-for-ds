import pandas as pd

df = pd.read_excel(r"E:\AMRUTA SY96\pydatasci\StressLevelDataset.xlsx")

print("Statistical Information")
print(df.describe(include="all"))
print("Amruta Lotale S097")
