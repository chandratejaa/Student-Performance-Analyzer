import pandas as pd

students = {
    "Name": ["Ravi", "Priya", "Teja", "Anu"],
    "Marks": [80, 90, 70, 60]
}
df = pd.DataFrame(students)

print(df)
print(df["Marks"].mean())
print(df["Marks"].max())
print(df["Marks"].min())
print(df["Name"])

print(df["Marks"])
print(df[df["Marks"] > 75])