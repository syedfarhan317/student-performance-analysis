import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("StudentsPerformance.csv")

print(df.head())

print(df.info())

print(df.columns)

print(df["gender"].value_counts())

df["gender"].value_counts().plot(kind="bar")

plt.title("Male vs Female Students")

plt.xlabel("Gender")

plt.ylabel("Count")

plt.tight_layout()

plt.savefig("gender_chart.png")

plt.show()

print("Average Math Score:", df["math score"].mean())

print("Average Reading Score:", df["reading score"].mean())

print("Average Writing Score:", df["writing score"].mean())

top_math = df["math score"].head(10)

top_math.plot(kind="bar")

plt.title("First 10 Students Math Scores")

plt.xlabel("Student")

plt.ylabel("Math Score")

plt.tight_layout()

plt.savefig("math_scores.png")

plt.show()