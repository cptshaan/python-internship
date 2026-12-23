import pandas as pd

df = pd.read_csv("marks.csv")
print("Average Maths:", df["Maths"].mean())

idx = df["Maths"].idxmax()
topper = df.loc[idx]
print("Topper in Maths:", topper["Student"], "-", topper["Maths"])