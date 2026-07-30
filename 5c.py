import pandas as pd

df = pd.read_excel(r"E:\AMRUTA SY96\pydatasci\StressLevelDataset.xlsx")

column = df.columns[0]

series = pd.Series(df[column])

print("Pandas Series")
print(series)
print("Amruta Lotale S097")
