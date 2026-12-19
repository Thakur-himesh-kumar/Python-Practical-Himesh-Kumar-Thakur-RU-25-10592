# Name: Himesh Kumar Thakur
# Roll Number: RU-25-10592
# Unit: 5
# Question Number: 5.2

import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

BASE = Path(__file__).resolve().parent
students = [
    ("Aarav", 85, 78, 90, 88, 82), ("Riya", 92, 89, 95, 91, 94),
    ("Kabir", 65, 70, 68, 72, 66), ("Neha", 74, 80, 76, 79, 73),
    ("Ishaan", 55, 61, 58, 63, 60), ("Meera", 88, 84, 86, 90, 87),
    ("Arjun", 42, 48, 45, 50, 46), ("Sara", 96, 94, 98, 95, 97),
    ("Dev", 71, 69, 75, 73, 70), ("Anaya", 82, 85, 80, 84, 83),
    ("Rahul", 38, 44, 41, 46, 40), ("Pooja", 77, 79, 81, 76, 80),
    ("Karan", 68, 65, 70, 67, 69), ("Tara", 90, 92, 88, 91, 89),
    ("Vikram", 59, 56, 62, 60, 58), ("Nisha", 86, 87, 84, 88, 85),
    ("Om", 49, 52, 47, 51, 50), ("Diya", 94, 90, 93, 96, 92),
    ("Manav", 73, 75, 71, 74, 72), ("Aditi", 81, 83, 85, 80, 82)
]
subjects = ["Python", "Maths", "Networking", "English", "DBMS"]
df = pd.DataFrame(students, columns=["Name"] + subjects)
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / (len(subjects) * 100) * 100

def grade(p):
    if p >= 90: return "A"
    if p >= 80: return "B"
    if p >= 70: return "C"
    if p >= 60: return "D"
    return "F"

df["Grade"] = df["Percentage"].apply(grade)
averages = df[subjects].mean()
print("Subject averages:")
print(averages.round(2))
print("\\nGrade distribution:")
print(df["Grade"].value_counts().sort_index())
print("\\nStudent results:")
print(df[["Name", "Total", "Percentage", "Grade"]].to_string(index=False))

# Chart 1: grouped-style subject average bar chart
fig, ax = plt.subplots(figsize=(9, 5))
bars = ax.bar(subjects, averages.values, label="Average marks")
ax.bar_label(bars, fmt="%.1f", padding=3)
ax.set_title("Average Marks by Subject")
ax.set_ylabel("Average marks (out of 100)")
ax.set_ylim(0, 110)
ax.grid(axis="y", alpha=0.3)
ax.legend()
fig.tight_layout()
fig.savefig(BASE / "subject_average_bar.png", dpi=300)
plt.close(fig)

# Chart 2: grade distribution pie chart
counts = df["Grade"].value_counts().sort_index()
fig, ax = plt.subplots(figsize=(7, 6))
explode = [0.08 if value == counts.max() else 0 for value in counts.values]
ax.pie(counts.values, labels=counts.index, autopct="%1.1f%%",
       startangle=90, explode=explode, shadow=True)
ax.set_title("Student Grade Distribution")
ax.legend(counts.index, title="Grades", loc="best")
fig.tight_layout()
fig.savefig(BASE / "grade_distribution_pie.png", dpi=300)
plt.close(fig)

# Chart 3: percentage histogram
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=8, edgecolor="black", label="Students")
ax.set_title("Distribution of Overall Percentages")
ax.set_xlabel("Percentage")
ax.set_ylabel("Number of students")
ax.grid(axis="y", alpha=0.3)
ax.legend()
fig.tight_layout()
fig.savefig(BASE / "percentage_histogram.png", dpi=300)
plt.close(fig)

print("\\nSaved three chart images at 300 DPI.")
