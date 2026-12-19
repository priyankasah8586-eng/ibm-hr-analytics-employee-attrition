-- IBM HR Analytics: Employee Attrition Analysis
-- Database: Oracle APEX
-- Table: HR_EMPLOYEES

-- 1. Overall Employee Attrition
SELECT
    Attrition,
    COUNT(*) AS Total_Employees
FROM HR_EMPLOYEES
GROUP BY Attrition;


-- 2. Department-wise Employee Attrition
SELECT
    Department,
    COUNT(*) AS Employees_Left
FROM HR_EMPLOYEES
WHERE Attrition = 'Yes'
GROUP BY Department
ORDER BY Employees_Left DESC;


-- 3. Overtime vs Employee Attrition
SELECT
    OverTime,
    Attrition,
    COUNT(*) AS Total_Employees
FROM HR_EMPLOYEES
GROUP BY OverTime, Attrition
ORDER BY OverTime, Attrition;


-- 4. Job Role-wise Employee Attrition
SELECT
    JobRole,
    COUNT(*) AS Employees_Left
FROM HR_EMPLOYEES
WHERE Attrition = 'Yes'
GROUP BY JobRole
ORDER BY Employees_Left DESC;


-- 5. Average Monthly Income by Attrition
SELECT
    Attrition,
    ROUND(AVG(MonthlyIncome), 2) AS Avg_Monthly_Income
FROM HR_EMPLOYEES
GROUP BY Attrition;


-- 6. Average Years at Company by Attrition
SELECT
    Attrition,
    ROUND(AVG(YearsAtCompany), 2) AS Avg_Years_At_Company
FROM HR_EMPLOYEES
GROUP BY Attrition;


-- 7. Business Travel-wise Employee Attrition
SELECT
    BusinessTravel,
    COUNT(*) AS Employees_Left
FROM HR_EMPLOYEES
WHERE Attrition = 'Yes'
GROUP BY BusinessTravel
ORDER BY Employees_Left DESC;


-- 8. Age Group-wise Employee Attrition
SELECT
    CASE
        WHEN "¿AGE" < 25 THEN 'Under 25'
        WHEN "¿AGE" BETWEEN 25 AND 34 THEN '25-34'
        WHEN "¿AGE" BETWEEN 35 AND 44 THEN '35-44'
        WHEN "¿AGE" BETWEEN 45 AND 54 THEN '45-54'
        ELSE '55+'
    END AS Age_Group,
    COUNT(*) AS Employees_Left
FROM HR_EMPLOYEES
WHERE Attrition = 'Yes'
GROUP BY
    CASE
        WHEN "¿AGE" < 25 THEN 'Under 25'
        WHEN "¿AGE" BETWEEN 25 AND 34 THEN '25-34'
        WHEN "¿AGE" BETWEEN 35 AND 44 THEN '35-44'
        WHEN "¿AGE" BETWEEN 45 AND 54 THEN '45-54'
        ELSE '55+'
    END
ORDER BY Age_Group;


-- 9. Job Satisfaction-wise Employee Attrition
SELECT
    JobSatisfaction,
    COUNT(*) AS Employees_Left
FROM HR_EMPLOYEES
WHERE Attrition = 'Yes'
GROUP BY JobSatisfaction
ORDER BY JobSatisfaction;


-- 10. Overall Employee Attrition Rate
SELECT
    COUNT(CASE WHEN Attrition = 'Yes' THEN 1 END) AS Employees_Left,
    COUNT(*) AS Total_Employees,
    ROUND(
        100 * COUNT(CASE WHEN Attrition = 'Yes' THEN 1 END) / COUNT(*),
        2
    ) AS Attrition_Rate_Percent
FROM HR_EMPLOYEES;
