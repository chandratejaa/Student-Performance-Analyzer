import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("students.csv")

plt.figure(figsize=(8,5))

plt.bar(df["Name"], df["Marks"])

plt.title("Student Performance Analysis")
plt.xlabel("Student Name")
plt.ylabel("Marks")

plt.grid(axis="y")

plt.show()