
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Create marks array (4 students x 3 subjects)

marks = np.array([
    [80, 75, 90],
    [70, 85, 88],
    [95, 90, 92],
    [60, 65, 70]
])

# Print array
print("Marks:")
print(marks)

# Shape
print("\nShape:", marks.shape)

# Student averages (axis=1)
student_avg = np.mean(marks, axis=1)
print("\nStudent averages:", student_avg)

# Subject averages (axis=0)
subject_avg = np.mean(marks, axis=0)
print("\nSubject averages:", subject_avg)

# Add 5 grace marks

grace_marks = marks + 5

print("\nMarks after grace marks:")
print(grace_marks)

# Weighted scores

weights = np.array([0.3, 0.3, 0.4])

weighted_scores = np.dot(marks, weights)

print("\nWeighted Scores:")
print(weighted_scores)

# Pandas - Load Employee Data

df = pd.read_csv("data/employees.csv")

print("\nEmployee Data:")
print(df)

# Dataset Information

print("\nData Information:")
df.info()

# Statistical Summary

print("\nStatistical Summary:")
print(df.describe())

# loc - Select rows by label

print("\nUsing loc:")
print(df.loc[0:2, ["name", "salary"]])

# iloc - Select rows by position

print("\nUsing iloc:")
print(df.iloc[0:3, 0:3])

# Employees with salary above 50000

high_salary = df[df["salary"] > 50000]

print("\nHigh Salary Employees:")
print(high_salary)

# IT Department employees

it_employees = df[df["department"] == "IT"]

print("\nIT Employees:")
print(it_employees)

# Data Cleaning

# Create a copy of original dataframe
df_dirty = df.copy()

# Add 2 missing salaries
df_dirty.loc[1, "salary"] = np.nan
df_dirty.loc[3, "salary"] = np.nan

# Add one duplicate row
df_dirty = pd.concat(
    [df_dirty, df_dirty.iloc[[0]]],
    ignore_index=True
)

print("\nDirty Data:")
print(df_dirty)

print("\nMissing Values:")
print(df_dirty.isnull().sum())

print("\nDuplicate Rows:")
print(df_dirty.duplicated().sum())

# Fill missing salary with median

median_salary = df_dirty["salary"].median()

df_dirty["salary"] = df_dirty["salary"].fillna(median_salary)

print("\nMedian Salary:", median_salary)

print("\nAfter Filling Missing Salaries:")
print(df_dirty)

# Remove duplicate rows

df_dirty = df_dirty.drop_duplicates()

print("\nAfter Removing Duplicates:")
print("Total Rows:", len(df_dirty))

# Correct data types

df_dirty["id"] = df_dirty["id"].astype(int)
df_dirty["salary"] = df_dirty["salary"].astype(int)

print("\nCorrect Data Types:")
print(df_dirty.dtypes)

# Save cleaned employee data

df_dirty.to_csv("data/cleaned_employees.csv", index=False)

print("\nCleaned data saved successfully")

# Load departments data

departments = pd.read_csv("data/departments.csv")

print("\nDepartments Data:")
print(departments)

# Inner Join

inner_join = pd.merge(
    df_dirty,
    departments,
    on="department",
    how="inner"
)

print("\nInner Join:")
print(inner_join)

# Left Join

left_join = pd.merge(
    df_dirty,
    departments,
    on="department",
    how="left"
)

print("\nLeft Join:")
print(left_join)

# Outer Join

outer_join = pd.merge(
    df_dirty,
    departments,
    on="department",
    how="outer",
    indicator=True
)

print("\nOuter Join:")
print(outer_join)

# Find departments without employees

empty_departments = outer_join[
    outer_join["_merge"] == "right_only"
]

print("\nDepartments without employees:")
print(empty_departments["department"].unique())


# GroupBy Department

department_summary = df_dirty.groupby("department").agg(
    headcount=("id", "count"),
    average_salary=("salary", "mean"),
    maximum_salary=("salary", "max")
)

print("\nDepartment Summary:")
print(department_summary)


# BAR CHART
plt.figure(figsize=(8, 5))

department_summary["average_salary"].plot(
    kind="bar",
    color="skyblue",
    label="Average Salary"
)

plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.legend()
plt.tight_layout()
plt.savefig("reports/bar_chart.png")
plt.close()

print("Bar chart saved")
print("Insight: IT has the highest average salary.")


# HISTOGRAM
plt.figure(figsize=(8, 5))

plt.hist(df_dirty["salary"], bins=5,
         color="orange", edgecolor="black",
         label="Salary")

plt.title("Employee Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Number of Employees")
plt.legend()
plt.tight_layout()
plt.savefig("reports/histogram.png")
plt.close()

print("Histogram saved")
print("Insight: Salaries are spread across different ranges.")


# SCATTER PLOT
plt.figure(figsize=(8, 5))

plt.scatter(df_dirty["id"], df_dirty["salary"],
            color="green", label="Employees")

plt.title("Employee ID vs Salary")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.legend()
plt.tight_layout()
plt.savefig("reports/scatter_plot.png")
plt.close()

print("Scatter plot saved")
print("Insight: Employee salaries vary by employee ID.")


# LINE CHART
plt.figure(figsize=(8, 5))

plt.plot(department_summary.index,
         department_summary["maximum_salary"],
         marker="o", color="red",
         label="Maximum Salary")

plt.title("Maximum Salary by Department")
plt.xlabel("Department")
plt.ylabel("Maximum Salary")
plt.legend()
plt.tight_layout()
plt.savefig("reports/line_chart.png")
plt.close()

print("Line chart saved")
print("Insight: Finance has the highest maximum salary.")


