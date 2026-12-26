# Get test scores from an API, work out the averages and draw a bar chart.

import matplotlib.pyplot as plt
import requests

URL = "http://localhost:8000/scores"
SUBJECTS = ["maths", "science", "english"]

response = requests.get(URL, timeout=10)
response.raise_for_status()
students = response.json()

names = []
averages = []
for student in students:
    total = sum(student[subject] for subject in SUBJECTS)
    names.append(student["name"])
    averages.append(total / len(SUBJECTS))

class_average = sum(averages) / len(averages)

for name, average in zip(names, averages):
    print(f"{name:<8} {average:.1f}")
print(f"Class average: {class_average:.1f}")

fig, ax = plt.subplots(figsize=(8, 4.5))
bars = ax.bar(names, averages, width=0.55, color="#2a78d6")
ax.bar_label(bars, fmt="%.1f", label_type="center", color="white")
ax.axhline(class_average, color="#52514e", linestyle="--", linewidth=1.2)
ax.text(
    1.01, class_average, f"Class average\n{class_average:.1f}",
    transform=ax.get_yaxis_transform(), va="center", color="#52514e",
)
ax.set_title("Average test score per student", loc="left")
ax.set_ylabel("Average score (out of 100)")
ax.set_ylim(0, 100)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("scores.png", dpi=200)
print("Chart saved as scores.png")
