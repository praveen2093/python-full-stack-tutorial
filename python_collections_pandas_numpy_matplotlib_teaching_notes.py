"""
Python Teaching Notes for Fresh Graduates
Topic Flow:
1. Lists
2. Tuples
3. Dictionaries
4. Pandas DataFrames
5. NumPy Basics
6. Matplotlib Basics
7. Pandas + Visualization

Audience:
Telugu-speaking students who recently completed college and are starting Python.

Teaching Style:
- Simple English
- Daily routine examples
- Light classroom chat
- Line-by-line comments
- Practical examples

How to Teach:
Run this file section by section.
Pause after every section and ask students to predict the output.

Required packages for later sections:
pip install pandas numpy matplotlib openpyxl
"""

import os
from pathlib import Path

OUTPUT_DIR = Path(os.getcwd()) / "pythonCollections"
print("Generated files will be saved in:", OUTPUT_DIR)
os.makedirs(OUTPUT_DIR, exist_ok=True)
MATPLOTLIB_CACHE_DIR = OUTPUT_DIR / "matplotlib_cache"
MATPLOTLIB_CACHE_DIR.mkdir(exist_ok=True)

# Matplotlib sometimes tries to write cache files in the user's home folder.
# In restricted lab systems, that folder may not be writable.
# So we tell Matplotlib to use our local generated files folder for cache.
os.environ.setdefault("MPLCONFIGDIR", str(MATPLOTLIB_CACHE_DIR))


def section(title):
    """Print a clean section heading."""
    print("\n" + "=" * 80)
    print(title)
    print("=" * 80)


def pause_message():
    """Small teaching pause message."""
    print("\nTeacher note: Pause here. Ask students: 'Output enti? Why?'")


# -----------------------------------------------------------------------------
# 1. LISTS
# -----------------------------------------------------------------------------

section("1. LISTS - Daily Shopping Bag Example")

# A list is like a shopping bag.
# We can add items, remove items, and change items.
# Real-life example: going to supermarket with a list of items.

shopping_items = ["rice", "milk", "eggs", "tea powder"]

print("Initial shopping list:", shopping_items)

# Accessing list items:
# Python index starts from 0.
# So first item is at index 0, second item at index 1, and so on.

print("First item:", shopping_items[0])
print("Second item:", shopping_items[1])

# Negative indexing:
# -1 means last item.
# Useful when we do not know the length of the list.

print("Last item:", shopping_items[-1])

# Adding a new item:
# append() adds one item at the end of the list.

shopping_items.append("sugar")
print("After adding sugar:", shopping_items)

# In Telugu classroom style:
# "append ante end lo add cheyyadam."

# Updating an item:
# Suppose we do not want tea powder. We want coffee powder.

shopping_items[3] = "coffee powder"
print("After replacing tea powder:", shopping_items)

# Removing an item:
# remove() removes the item by value.

shopping_items.remove("eggs")
print("After removing eggs:", shopping_items)

# List length:
# len() tells how many items are present.

print("Number of items:", len(shopping_items))

# Looping through a list:
# This is like reading every item from the shopping list one by one.

print("\nReading shopping list one by one:")
for item in shopping_items:
    print("Buy:", item)

pause_message()


section("1A. LISTS - Marks Example")

# Lists are very useful for storing marks.
# Example: marks of one student in 5 subjects.

marks = [78, 85, 90, 66, 72]

print("Marks:", marks)
print("Total marks:", sum(marks))
print("Highest mark:", max(marks))
print("Lowest mark:", min(marks))
print("Average marks:", sum(marks) / len(marks))

# Sorting:
# sorted() returns a sorted version.
# It does not permanently change the original list.

print("Sorted marks:", sorted(marks))
print("Original marks after sorted():", marks)

# sort() changes the original list.

marks.sort()
print("Original marks after sort():", marks)

pause_message()


# -----------------------------------------------------------------------------
# 2. TUPLES
# -----------------------------------------------------------------------------

section("2. TUPLES - Fixed Data Example")

# A tuple is like a fixed ID card.
# Once created, we should not change it.
# Real-life example: date of birth, Aadhaar number parts, coordinates.

student_basic_details = ("Rahul", 101, "CSE")

print("Student tuple:", student_basic_details)

# Accessing tuple elements is similar to lists.

print("Name:", student_basic_details[0])
print("Roll number:", student_basic_details[1])
print("Branch:", student_basic_details[2])

# Tuples are immutable.
# Immutable means we cannot change items directly.
# The below line would cause an error, so it is commented.

# student_basic_details[1] = 999

print("Tuple cannot be changed directly. It is useful for fixed data.")

# Single element tuple:
# Very important beginner point.
# Without comma, Python does not treat it as tuple.

not_tuple = ("Hyderabad")
single_tuple = ("Hyderabad",)

print("Type without comma:", type(not_tuple))
print("Type with comma:", type(single_tuple))

pause_message()


section("2A. TUPLES - Bus Route Example")

# Imagine bus stops in a fixed route.
# The route order should not change accidentally.

bus_route = ("Home", "Bus Stop", "College Gate", "Classroom")

print("Bus route:", bus_route)
print("Starting point:", bus_route[0])
print("Destination:", bus_route[-1])
print("Middle journey:", bus_route[1:3])

# Tuple unpacking:
# We can assign tuple values to separate variables.

start, stop1, stop2, end = bus_route

print("Start:", start)
print("End:", end)

pause_message()


# -----------------------------------------------------------------------------
# 3. DICTIONARIES
# -----------------------------------------------------------------------------

section("3. DICTIONARIES - Student ID Card Example")

# A dictionary stores data in key-value pairs.
# Real-life example: student ID card.
# Key is like field name: Name, Roll No, Branch.
# Value is the actual data: Asha, 102, ECE.

student = {
    "name": "Asha",
    "roll_no": 102,
    "branch": "ECE",
    "cgpa": 8.7,
}

print("Student dictionary:", student)

# Accessing value using key:

print("Student name:", student["name"])
print("Student branch:", student["branch"])

# Safer access using get():
# If key is missing, get() will not crash.

print("Email:", student.get("email", "Email not available"))

# Adding a new key-value pair:

student["email"] = "asha@example.com"
print("After adding email:", student)

# Updating an existing value:

student["cgpa"] = 9.0
print("After updating CGPA:", student)

# Removing a key:

removed_email = student.pop("email")
print("Removed email:", removed_email)
print("After removing email:", student)

pause_message()


section("3A. DICTIONARIES - Mobile Contacts Example")

# A phone contact list is a perfect dictionary example.
# Name is key, phone number is value.

contacts = {
    "amma": "9876543210",
    "nanna": "9123456780",
    "friend": "9000000001",
}

print("Contacts:", contacts)
print("Amma number:", contacts["amma"])

# Checking if a contact exists:

search_name = "teacher"

if search_name in contacts:
    print(search_name, "number is", contacts[search_name])
else:
    print(search_name, "not found in contacts")

# Looping through dictionary:

print("\nAll contacts:")
for name, phone in contacts.items():
    print(name, "->", phone)

pause_message()


section("3B. DICTIONARY COMPREHENSION - Quick Table Example")

# Dictionary comprehension creates dictionaries in one line.
# Example: number and its square.

squares = {number: number * number for number in range(1, 6)}

print("Squares dictionary:", squares)

# Classroom explanation:
# number before colon becomes key.
# number * number after colon becomes value.

pause_message()


# -----------------------------------------------------------------------------
# 4. PANDAS
# -----------------------------------------------------------------------------

section("4. PANDAS DATAFRAME - Classroom Marks Table")

import pandas as pd

student_data = {
    "Roll_No": [101, 102, 103, 104, 105],
    "Name": ["Asha", "Ravi", "Meena", "Kiran", "John"],
    "Branch": ["CSE", "ECE", "CSE", "ME", "EEE"],
    "Marks": [88, 76, 91, 84, 79],
    "Attendance": [92, 85, 95, 80, 78],
}

# pd.DataFrame() converts dictionary data into table format.
students_df = pd.DataFrame(student_data)

print("Students DataFrame:")
print(students_df)

print("\nFirst 3 rows:")
print(students_df.head(3))

print("\nDataFrame shape:")
print(students_df.shape)

print("\nColumn names:")
print(students_df.columns)

print("\nOnly Name and Marks columns:")
print(students_df[["Name", "Marks"]])

print("\nStudents with marks greater than 80:")
print(students_df[students_df["Marks"] > 80])

# Add a new column.
# Result is Pass if Marks >= 40, otherwise Fail.

students_df["Result"] = students_df["Marks"].apply(
    lambda marks: "Pass" if marks >= 40 else "Fail"
)

print("\nAfter adding Result column:")
print(students_df)

pause_message()


section("4A. PANDAS EXPORT AND IMPORT")

# Exporting means saving DataFrame data to a file.
# Importing means reading file data back into Python.

csv_path = OUTPUT_DIR / "students.csv"
tsv_path = OUTPUT_DIR / "students.tsv"
json_path = OUTPUT_DIR / "students.json"
excel_path = OUTPUT_DIR / "students.xlsx"

# CSV: comma-separated values.
students_df.to_csv(csv_path, index=False)
print("CSV exported:", csv_path)

# TSV: tab-separated values.
students_df.to_csv(tsv_path, sep="\t", index=False)
print("TSV exported:", tsv_path)

# JSON: commonly used in web/API data.
students_df.to_json(json_path, orient="records", indent=4)
print("JSON exported:", json_path)

# Excel: commonly used in colleges and offices.
students_df.to_excel(excel_path, index=False)
print("Excel exported:", excel_path)

# Reading the files back.

csv_df = pd.read_csv(csv_path)
tsv_df = pd.read_csv(tsv_path, sep="\t")
json_df = pd.read_json(json_path)

print("\nImported CSV:")
print(csv_df.head())

print("\nImported TSV:")
print(tsv_df.head())

print("\nImported JSON:")
print(json_df.head())

if excel_path.exists():
    excel_df = pd.read_excel(excel_path)
    print("\nImported Excel:")
    print(excel_df.head())

pause_message()


# -----------------------------------------------------------------------------
# 5. NUMPY
# -----------------------------------------------------------------------------

section("5. NUMPY BASICS - Fast Numerical Calculations")

import numpy as np

# NumPy is useful for numerical calculations.
# A NumPy array is like a list, but faster and more powerful for numbers.

daily_steps = np.array([4500, 6200, 7000, 3000, 8500, 9000, 10000])
len(daily_steps)  # Length of the array

print("Daily steps:", daily_steps)
print("Total steps in week:", np.sum(daily_steps))
print("Average steps:", np.mean(daily_steps))
print("Maximum steps:", np.max(daily_steps))
print("Minimum steps:", np.min(daily_steps))
print("Standard deviation:", np.std(daily_steps))

# Array operation:
# Suppose every day student walks 500 extra steps.
# NumPy can add 500 to every element directly.

improved_steps = daily_steps + 500
print("After adding 500 steps daily:", improved_steps)


# Boolean filtering:
# Find days where steps are greater than 7000.

active_days = daily_steps[daily_steps > 7000]
print("Days with more than 7000 steps:", active_days)

pause_message()


section("5A. NUMPY - Marks Calculation Example")

marks_array = np.array(
    [
        [78, 84, 80],
        [45, 51, 49],
        [88, 92, 90],
        [67, 70, 65],
        [91, 89, 94],
    ]
)

print("Marks array:")
print(marks_array)

# axis=1 means row-wise calculation.
# Here, row-wise sum gives total marks of each student.

total_marks = np.sum(marks_array, axis=1)
print("Total marks of each student:", total_marks)
average_marks = np.mean(marks_array, axis=1)

print("Total marks of each student:", total_marks)
print("Average marks of each student:", average_marks)

# axis=0 means column-wise calculation.
# Here, column-wise average gives subject average.

subject_average = np.mean(marks_array, axis=0)
print("Subject-wise average:", subject_average)

pause_message()


# -----------------------------------------------------------------------------
# 6. MATPLOTLIB
# -----------------------------------------------------------------------------

section("6. MATPLOTLIB BASICS - Visual Storytelling")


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
plt.grid(True)
line_chart_path = OUTPUT_DIR / "tea_cups_line_chart.png"
plt.savefig(line_chart_path, bbox_inches="tight")
plt.close()

print("Line chart saved:", line_chart_path)

# Bar chart:
# Good for comparing categories.

subjects = ["Maths", "Python", "English", "Physics"]
marks = [78, 92, 81, 74]

plt.figure(figsize=(8, 4))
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

if pd is not None and plt is not None:
    # Now we combine Pandas and Matplotlib.
    # Pandas manages the table.
    # Matplotlib creates charts from the table.

    result_data = {
        "Name": ["Asha", "Ravi", "Meena", "Kiran", "John", "Divya"],
        "Branch": ["CSE", "ECE", "CSE", "ME", "EEE", "CSE"],
        "Marks": [88, 76, 91, 84, 79, 95],
        "Attendance": [92, 85, 95, 80, 78, 96],
    }

    results_df = pd.DataFrame(result_data)

    print("Results DataFrame:")
    print(results_df)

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
    plt.title("Branch-wise Average Marks")
    plt.xlabel("Branch")
    plt.ylabel("Average Marks")
    plt.xticks(rotation=0)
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

    pause_message()


# -----------------------------------------------------------------------------
# API EXAMPLE
# -----------------------------------------------------------------------------

section("8. SIMPLE API DATA READING - Online Users Example")

if pd is not None:
    # API means Application Programming Interface.
    # Simple meaning:
    # One software asks another software for data.
    #
    # We use a free sample API for practice.
    # Internet is required for this section.

    api_url = "https://jsonplaceholder.typicode.com/users"

    try:
        users_df = pd.read_json(api_url)

        print("API data loaded successfully.")
        print(users_df[["id", "name", "username", "email"]].head())

        api_output_path = OUTPUT_DIR / "api_users.csv"
        users_df[["id", "name", "username", "email"]].to_csv(
            api_output_path, index=False
        )

        print("API users exported:", api_output_path)

    except Exception as error:
        print("Could not read API data.")
        print("Reason:", error)
        print("Check internet connection or try again later.")

    pause_message()


# -----------------------------------------------------------------------------
# FINAL TEACHING ROADMAP
# -----------------------------------------------------------------------------

section("9. HOW TO TEACH THESE TOPICS EASILY")

print(
    """
Suggested teaching order:

Day 1: Lists
- Use shopping bag, marks list, daily tasks examples.
- Focus on indexing, append, remove, loop.

Day 2: Tuples
- Use ID card, bus route, date of birth examples.
- Focus on immutability and unpacking.

Day 3: Dictionaries
- Use student ID card and mobile contacts examples.
- Focus on key-value pairs, get(), items(), update().

Day 4: Pandas DataFrame
- Use Excel sheet comparison.
- Create student marks table.
- Teach head(), shape, columns, filtering.

Day 5: Pandas Export/Import
- Export CSV, TSV, JSON, Excel.
- Import same files back.
- Explain real office/college use cases.

Day 6: NumPy
- Use marks, steps, expenses examples.
- Focus on array, sum, mean, min, max, filtering.

Day 7: Matplotlib
- Use tea cups, marks, attendance examples.
- Teach line, bar, scatter.

Day 8: Pandas + Visualization
- Analyze student data.
- Create summary and charts.
- Tell students: data table + chart = story.

Fun engagement ideas:
- Ask students to guess output before running.
- Use local examples: mess bill, bus pass, attendance, chai count.
- Give small challenges after every concept.
- Let students change values and rerun.
- Say: 'Code ni chudakandi, story ni chudandi. Data story chepthundi.'
"""
)


section("10. STUDENT TASKS")

print(
    """
Task 1: Lists
Create a list of 7 daily expenses.
Print total expense, highest expense, lowest expense, and average expense.

Task 2: Tuples
Create a tuple for one student's fixed details:
(name, roll number, branch, college)
Access and print each value.

Task 3: Dictionaries
Create a dictionary for a mobile contact book.
Add 5 contacts.
Search for one contact using input.

Task 4: Pandas
Create a DataFrame with 10 students.
Columns: Roll_No, Name, Branch, Marks, Attendance.
Filter students with marks above 75.

Task 5: Export and Import
Export the student DataFrame to CSV, TSV, JSON, and Excel.
Import all files back and print first 5 rows.

Task 6: NumPy
Create a NumPy array of monthly expenses.
Find total, average, maximum, and minimum expense.

Task 7: Matplotlib
Create a bar chart showing subject-wise marks.
Save the chart as a PNG file.

Task 8: Pandas + Visualization
Group students by branch and find average marks.
Create a bar chart for branch-wise average marks.

Task 9: API
Read sample API data from:
https://jsonplaceholder.typicode.com/users
Convert it into a DataFrame.
Export id, name, username, and email to CSV.

Task 10: Mini Project
Create a student performance analysis program:
- Create student data
- Calculate total and average
- Assign Pass/Fail
- Export final result
- Create one chart
"""
)


section("END")
print("Teaching script completed. Happy teaching! Artham ayyinda? Practice start cheddam.")
