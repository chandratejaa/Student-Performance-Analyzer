import pandas as pd

df = pd.read_csv("students.csv")

print("Dataset")
print(df)

print("\nAverage Marks:")
print(df["Marks"].mean())

print("\nHighest Marks:")
print(df["Marks"].max())

print("\nLowest Marks:")
print(df["Marks"].min())

print("\nTop 2 Students:")
print(df.sort_values("Marks", ascending=False).head(2))

print("\nStudents Scoring >= 80")
print(df[df["Marks"] >= 80])