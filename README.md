# IBM HR Analytics – Employee Attrition Analysis

## Project Overview
This project analyzes employee data to understand the factors influencing employee attrition. It uses Python, SQL, and Power BI to explore HR data, identify workforce patterns, and present insights through an interactive dashboard.

## Objectives
- Analyze overall employee attrition.
- Identify departments and job roles with higher attrition.
- Explore the relationship between overtime and attrition.
- Understand how age, income, job satisfaction, and work experience relate to attrition.
- Present key HR insights through a Power BI dashboard.

## Tools & Technologies
- **Python:** Data cleaning, analysis, and visualization
- **Pandas & Matplotlib:** Data manipulation and charts
- **SQL (Oracle APEX):** Database queries and analysis
- **Power BI:** Interactive dashboard and data visualization

## Key Findings
- Total employees analyzed: **1,470**
- Employees who left: **237**
- Overall attrition rate: **16.12%**

## Project Structure
```text
HR-Analytics/
├── dataset/
│   └── dataset.csv
├── visualizations/
│   ├── attrition_chart.png
│   ├── department_attrition.png
│   ├── experience_attrition.png
│   ├── gender_attrition.png
│   ├── income_attrition.png
│   ├── overtime_attrition.png
│   └── satisfaction_attrition.png
├── .gitignore
├── main.py
├── HR Analytics Dashboard.pbix
├── HR Analytics Dashboard.pdf
├── IBM.png
└── README.md
```
### SQL Analysis

SQL queries were written and executed using Oracle APEX to analyze employee attrition based on department, job role, overtime, business travel, age group, job satisfaction, income, and years at the company.

**SQL File:** [`analysis.sql`](sql/analysis.sql)

## Dashboard
The Power BI dashboard presents employee attrition through KPI cards, charts, and interactive filtering.

## Conclusion
This project demonstrates how data analysis and visualization can help organizations understand employee attrition patterns and support data-driven HR decisions.

https://github.com/priyankasah8586-eng/ibm-hr-analytics-employee-attrition
