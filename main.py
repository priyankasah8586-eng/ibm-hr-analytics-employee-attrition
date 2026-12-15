import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("dataset/dataset.csv", sep="\t")

"""print(df.head())

print(df.info())

print(df.describe())

# Check missing values
print("\nMissing Values in Each Column:")
print(df.isnull().sum())

print("\nTotal Missing Values:", df.isnull().sum().sum())

print("\nTotal Duplicate rows:")
print(df.duplicated().sum())

print("\nEmployee Attrition count:")
print(df['Attrition'].value_counts())

total_employees  = len(df)

employees_left = (df["Attrition"] == "Yes").sum()

attrition_rate = (employees_left / total_employees) * 100

print("\nTotal Employees:", total_employees)
print("Employees Left:", employees_left)
print("Attrition Rate:", round(attrition_rate, 2), "%")

print("\nDepartment-wise Attrition:")

department_attrition = df[df["Attrition"] == "Yes"]["Department"].value_counts()

print(department_attrition)

# Department-wise Attrition Rate
department_rate = pd.crosstab(
    df["Department"],
    df["Attrition"],
    normalize="index"
) * 100

print("\nDepartment-wise Attrition Rate (%):")
print(department_rate["Yes"].round(2))

gender_attrition = pd.crosstab(
    df["Gender"],
    df["Attrition"]
)

print("\nGender-wise Attrition:")
print(gender_attrition)

# Gender-wise Attrition Rate
gender_rate = pd.crosstab(
    df["Gender"],
    df["Attrition"],
    normalize="index"
) * 100

print("\nGender-wise Attrition Rate (%):")
print(gender_rate["Yes"].round(2))

# Create Age Groups
df["AgeGroup"] = pd.cut(
    df["Age"],
    bins=[17, 25, 35, 45, 55, 65],
    labels=["18-25", "26-35", "36-45", "46-55", "56-65"]
)

# Age-wise Attrition Count
age_attrition = pd.crosstab(
    df["AgeGroup"],
    df["Attrition"]
)

print("\nAge-wise Attrition:")
print(age_attrition)

# Overtime-wise Attrition Analysis
overtime_attrition = pd.crosstab(
    df["OverTime"],
    df["Attrition"]
)

print("\nOvertime-wise Attrition:")
print(overtime_attrition)

# Job Satisfaction-wise Attrition
satisfaction_attrition = pd.crosstab(
    df["JobSatisfaction"],
    df["Attrition"]
)

print("\nJob Satisfaction-wise Attrition:")
print(satisfaction_attrition)

# Job Satisfaction-wise Attrition
satisfaction_attrition = pd.crosstab(
    df["JobSatisfaction"],
    df["Attrition"]
)

print("\nJob Satisfaction-wise Attrition:")
print(satisfaction_attrition)

# Monthly Income Analysis
income_attrition = df.groupby("Attrition")["MonthlyIncome"].mean()

print("\nAverage Monthly Income by Attrition:")
print(income_attrition.round(2))

# Average Years at Company by Attrition
experience_attrition = df.groupby("Attrition")["YearsAtCompany"].mean()

print("\nAverage Years at Company by Attrition:")
print(experience_attrition.round(2))

# Overtime-wise Attrition Rate
overtime_rate = pd.crosstab(
    df["OverTime"],
    df["Attrition"],
    normalize="index"
) * 100

print("\nOvertime-wise Attrition Rate (%):")
print(overtime_rate["Yes"].round(2))

import matplotlib.pyplot as plt

# Employee Attrition Chart
attrition_count = df["Attrition"].value_counts()

plt.figure(figsize=(7, 5))
attrition_count.plot(kind="bar")

plt.title("Employee Attrition Analysis")
plt.xlabel("Attrition")
plt.ylabel("Number of Employees")
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("visualizations/attrition_chart.png")
plt.show()


# Department-wise Attrition Chart
department_attrition = df[df["Attrition"] == "Yes"]["Department"].value_counts()

plt.figure(figsize=(8, 5))
department_attrition.plot(kind="bar")

plt.title("Department-wise Employee Attrition")
plt.xlabel("Department")
plt.ylabel("Employees Left")
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("visualizations/department_attrition.png")
plt.show()

# Gender-wise Attrition Chart
gender_attrition = df[df["Attrition"] == "Yes"]["Gender"].value_counts()

plt.figure(figsize=(7, 5))
gender_attrition.plot(kind="bar")

plt.title("Gender-wise Employee Attrition")
plt.xlabel("Gender")
plt.ylabel("Employees Left")
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("visualizations/gender_attrition.png")
plt.show()

# Overtime-wise Attrition Chart
overtime_attrition = df[df["Attrition"] == "Yes"]["OverTime"].value_counts()

plt.figure(figsize=(7, 5))
overtime_attrition.plot(kind="bar")

plt.title("Overtime-wise Employee Attrition")
plt.xlabel("OverTime")
plt.ylabel("Employees Left")
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("visualizations/overtime_attrition.png")
plt.show()

# Job Satisfaction-wise Attrition Chart
satisfaction_attrition = df[df["Attrition"] == "Yes"]["JobSatisfaction"].value_counts().sort_index()

plt.figure(figsize=(7, 5))
satisfaction_attrition.plot(kind="bar")

plt.title("Job Satisfaction-wise Employee Attrition")
plt.xlabel("Job Satisfaction Level")
plt.ylabel("Employees Left")
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("visualizations/satisfaction_attrition.png")
plt.show()

# Job Satisfaction-wise Attrition Chart
satisfaction_attrition = df[df["Attrition"] == "Yes"]["JobSatisfaction"].value_counts().sort_index()

plt.figure(figsize=(7, 5))
satisfaction_attrition.plot(kind="bar")

plt.title("Job Satisfaction-wise Employee Attrition")
plt.xlabel("Job Satisfaction Level")
plt.ylabel("Employees Left")
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("visualizations/satisfaction_attrition.png")
plt.show()


# Average Monthly Income by Attrition
income_attrition = df.groupby("Attrition")["MonthlyIncome"].mean()

plt.figure(figsize=(7, 5))
income_attrition.plot(kind="bar")

plt.title("Average Monthly Income by Attrition")
plt.xlabel("Attrition")
plt.ylabel("Average Monthly Income")
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("visualizations/income_attrition.png")
plt.show()

# Average Years at Company by Attrition
experience_attrition = df.groupby("Attrition")["YearsAtCompany"].mean()

plt.figure(figsize=(7, 5))
experience_attrition.plot(kind="bar")

plt.title("Average Years at Company by Attrition")
plt.xlabel("Attrition")
plt.ylabel("Average Years at Company")
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("visualizations/experience_attrition.png")
plt.show()

"""
