import os
from pathlib import Path

OUTPUT_DIR = Path(os.getcwd()) / "pythonCollections"
print("Generated files will be saved in:", OUTPUT_DIR)
os.makedirs(OUTPUT_DIR, exist_ok=True)

#  -----------------------------------------------------------------------------
# 6. MATPLOTLIB
# -----------------------------------------------------------------------------

print("6. MATPLOTLIB BASICS - Visual Storytelling")


import matplotlib.pyplot as plt

# Matplotlib is used to create charts.
# A chart explains data faster than a table.

days = ["Mon", "Tue", "Wed", "Thu", "Fri"]
tea_cups = [2, 3, 2, 4, 3]

# Line chart:
# Good for showing change over time.

plt.figure(figsize=(8, 4))
plt.plot(days, tea_cups, marker="o")
plt.title("Tea Cups Consumed During Week")
plt.xlabel("Day")
plt.ylabel("Number of Tea Cups")
plt.grid(False)
line_chart_path = OUTPUT_DIR / "tea_cups_line_chart.png"
plt.savefig(line_chart_path, bbox_inches="tight")
plt.close()
plt.show()

print("Line chart saved:", line_chart_path)

# Bar chart:
# Good for comparing categories.

subjects = ["Maths", "Python", "English", "Physics"]
marks = [78, 92, 81, 74]

plt.figure(figsize=(10, 5))
plt.bar(subjects, marks)
plt.title("Subject-wise Marks")
plt.xlabel("Subjects")
plt.ylabel("Marks")
bar_chart_path = OUTPUT_DIR / "subject_marks_bar_chart.png"
plt.savefig(bar_chart_path, bbox_inches="tight")
plt.close()

print("Bar chart saved:", bar_chart_path)

# Scatter plot:
# Good for checking relationship between two values.

attendance = [70, 75, 80, 85, 90, 95]
exam_marks = [60, 65, 72, 78, 85, 92]

plt.figure(figsize=(8, 4))
plt.scatter(attendance, exam_marks)
plt.title("Attendance vs Exam Marks")
plt.xlabel("Attendance Percentage")
plt.ylabel("Exam Marks")
scatter_path = OUTPUT_DIR / "attendance_vs_marks_scatter.png"
plt.savefig(scatter_path, bbox_inches="tight")
plt.close()

print("Scatter plot saved:", scatter_path)

pause_message()


# -----------------------------------------------------------------------------
# 7. PANDAS + VISUALIZATION
# -----------------------------------------------------------------------------

section("7. PANDAS + VISUALIZATION - Student Results Dashboard Style")

result_data = {
    "Name": ["Asha", "Ravi", "Meena", "Kiran", "John", "Divya"],
    "Branch": ["CSE", "ECE", "CSE", "ME", "EEE", "CSE"],
    "Marks": [88, 76, 91, 84, 79, 95],
    "Attendance": [92, 85, 95, 80, 78, 96],
}

results_df = pd.DataFrame(result_data)

print("Results DataFrame:")
print(results_df)
type(results_df)
type(result_data)

# Basic analysis:

print("\nAverage marks:", results_df["Marks"].mean())
print("Highest marks:", results_df["Marks"].max())
print("Lowest marks:", results_df["Marks"].min())

# Grouping:
# groupby() is used to summarize data category-wise.
# Example: average marks by branch.

branch_average = results_df.groupby("Branch")["Marks"].mean()


print("\nBranch-wise average marks:")
print(branch_average)

# Plot branch-wise average marks.

plt.figure(figsize=(8, 4))
branch_average.plot(kind="bar")
# plt.plot(branch_average, marker="o", color="red")  # Add line on top of bars
plt.title("Branch-wise Average Marks")
plt.xlabel("Branch")
plt.ylabel("Average Marks")
plt.xticks(rotation=20)
branch_chart_path = OUTPUT_DIR / "branch_wise_average_marks.png"
plt.savefig(branch_chart_path, bbox_inches="tight")
plt.close()

print("Branch-wise chart saved:", branch_chart_path)

# Plot student marks.

plt.figure(figsize=(8, 4))
plt.plot(results_df["Name"], results_df["Marks"], marker="o")
plt.title("Student Marks")
plt.xlabel("Student")
plt.ylabel("Marks")
plt.grid(True)
student_marks_path = OUTPUT_DIR / "student_marks_line_chart.png"
plt.savefig(student_marks_path, bbox_inches="tight")
plt.close()

print("Student marks chart saved:", student_marks_path)