import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("student_marks.csv")
df_clean = df.fillna(df.mean(numeric_only=True))

sub_avg = df_clean.drop(columns=["Students"]).mean(numeric_only=True)

df_clean["Average"] = df_clean.drop(columns=["Students"]).mean(axis=1, numeric_only=True)
top_students = df_clean.sort_values("Average", ascending=False)
print(df_clean)

plt.figure(figsize=(8,5))
sub_avg.plot(kind="bar", color='skyblue')
plt.title("Average Marks per Subject")
plt.xlabel("Subject")
plt.ylabel("Marks")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

plt.figure(figsize=(8,5))
plt.bar(top_students["Students"][:5], top_students["Average"][:5], color='orange')
plt.title("Top 5 Performers")
plt.xlabel("Student")
plt.ylabel("Average Marks")
plt.tight_layout()
plt.show()
