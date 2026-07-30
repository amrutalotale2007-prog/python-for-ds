import pandas as pd

df = pd.read_excel(r"E:\AMRUTA SY96\pydatasci\StressLevelDataset.xlsx")

column = df.columns[0]

series = pd.Series(df[column])

print("Original Series")
print(series)

print("\nFiltered Series")

print(series[series > series.mean()])
print("Amruta Lotale S097")
