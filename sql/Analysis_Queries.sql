-- Analytical Queries for Employee Productivity System

-- 1. Top 10 Productive Employees
SELECT TOP 10
    e.EmployeeID,
    e.Name,
    e.Department,
    p.ProductivityScore
FROM Employee e
JOIN Performance p
ON e.EmployeeID = p.EmployeeID
ORDER BY p.ProductivityScore DESC;

--2. Bottom 10 Productive Employees
SELECT TOP 10
    e.EmployeeID,
    e.Name,
    e.Department,
    p.ProductivityScore
FROM Employee e
JOIN Performance p
ON e.EmployeeID = p.EmployeeID
ORDER BY p.ProductivityScore ASC;

-- 3. Department-wise Average Productivity
SELECT
    e.Department,
    ROUND(AVG(p.ProductivityScore),2) AS AvgProductivity
FROM Employee e
JOIN Performance p
ON e.EmployeeID=p.EmployeeID
GROUP BY e.Department
ORDER BY AvgProductivity DESC;

-- 4. Department-wise Average Salary
SELECT
Department,
AVG(Salary) AS AverageSalary
FROM Employee
GROUP BY Department
ORDER BY AverageSalary DESC;

--5. Department-wise Attendance
SELECT
e.Department,
AVG(a.Attendance) AS AvgAttendance
FROM Employee e
JOIN Attendance a
ON e.EmployeeID=a.EmployeeID
GROUP BY e.Department;

-- 6. Highest Salary Employee
SELECT TOP 1
EmployeeID,
Name,
Department,
Salary
FROM Employee
ORDER BY Salary DESC;

-- 7. Lowest Salary Employee
SELECT TOP 1
EmployeeID,
Name,
Department,
Salary
FROM Employee
ORDER BY Salary ASC;

-- 8. Highest Attendance Employee
SELECT TOP 1
e.EmployeeID,
e.Name,
a.Attendance
FROM Employee e
JOIN Attendance a
ON e.EmployeeID=a.EmployeeID
ORDER BY a.Attendance DESC;

-- 9. Lowest Attendance Employee
SELECT TOP 1
e.EmployeeID,
e.Name,
a.Attendance
FROM Employee e
JOIN Attendance a
ON e.EmployeeID=a.EmployeeID
ORDER BY a.Attendance;

-- 10. Highest Quality Score
SELECT TOP 10
e.EmployeeID,
e.Name,
p.QualityScore
FROM Employee e
JOIN Performance p
ON e.EmployeeID=p.EmployeeID
ORDER BY p.QualityScore DESC;

-- 11. Average Performance Rating by Department
SELECT
e.Department,
AVG(p.PerformanceRating) AS AvgRating
FROM Employee e
JOIN Performance p
ON e.EmployeeID=p.EmployeeID
GROUP BY e.Department;

-- 12. Promotion vs Productivity
SELECT
e.Promotion,
AVG(p.ProductivityScore) AS AvgProductivity
FROM Employee e
JOIN Performance p
ON e.EmployeeID=p.EmployeeID
GROUP BY e.Promotion;

-- 13. Training Hours vs Productivity
SELECT
TrainingHours,
AVG(ProductivityScore) AS AvgProductivity
FROM Performance
GROUP BY TrainingHours
ORDER BY TrainingHours;

-- 14. Overtime vs Productivity
SELECT
a.OvertimeHours,
AVG(p.ProductivityScore) AS AvgProductivity
FROM Attendance a
JOIN Performance p
ON a.EmployeeID=p.EmployeeID
GROUP BY a.OvertimeHours
ORDER BY a.OvertimeHours;

-- 15. Experience vs Productivity
SELECT
e.Experience,
AVG(p.ProductivityScore) AS AvgProductivity
FROM Employee e
JOIN Performance p
ON e.EmployeeID=p.EmployeeID
GROUP BY e.Experience
ORDER BY e.Experience;

-- 16. Salary vs Productivity
SELECT
e.Name,
e.Salary,
p.ProductivityScore
FROM Employee e
JOIN Performance p
ON e.EmployeeID=p.EmployeeID
ORDER BY e.Salary DESC;

-- 17. Gender-wise Productivity
SELECT
e.Gender,
AVG(p.ProductivityScore) AvgProductivity
FROM Employee e
JOIN Performance p
ON e.EmployeeID=p.EmployeeID
GROUP BY e.Gender;

-- 18. Education-wise Productivity
SELECT
e.Education,
AVG(p.ProductivityScore) AvgProductivity
FROM Employee e
JOIN Performance p
ON e.EmployeeID=p.EmployeeID
GROUP BY e.Education;

-- 19. Attendance Above 95%
SELECT
e.Name,
a.Attendance
FROM Employee e
JOIN Attendance a
ON e.EmployeeID=a.EmployeeID
WHERE a.Attendance>95;

-- 20. Productivity Above 90
SELECT
e.Name,
p.ProductivityScore
FROM Employee e
JOIN Performance p
ON e.EmployeeID=p.EmployeeID
WHERE p.ProductivityScore>90;

-- 21. Productivity Below 50
SELECT
e.Name,
p.ProductivityScore
FROM Employee e
JOIN Performance p
ON e.EmployeeID=p.EmployeeID
WHERE p.ProductivityScore<50;

-- 22. Top 5 Departments by Productivity
SELECT TOP 5
e.Department,
AVG(p.ProductivityScore) AvgScore
FROM Employee e
JOIN Performance p
ON e.EmployeeID=p.EmployeeID
GROUP BY e.Department
ORDER BY AvgScore DESC;

-- 23. Average Working Hours by Department
SELECT
e.Department,
AVG(a.WorkingHours) AvgHours
FROM Employee e
JOIN Attendance a
ON e.EmployeeID=a.EmployeeID
GROUP BY e.Department;

-- 24. Total Projects Completed by Department
SELECT
e.Department,
SUM(p.ProjectsCompleted) TotalProjects
FROM Employee e
JOIN Performance p
ON e.EmployeeID=p.EmployeeID
GROUP BY e.Department;

-- 25. Total Tasks Completed by Department
SELECT
e.Department,
SUM(p.TasksCompleted) TotalTasks
FROM Employee e
JOIN Performance p
ON e.EmployeeID=p.EmployeeID
GROUP BY e.Department;

-- 26. Ranking Employees by Productivity
SELECT
e.Name,
e.Department,
p.ProductivityScore,
RANK() OVER(ORDER BY p.ProductivityScore DESC) AS RankNo
FROM Employee e
JOIN Performance p
ON e.EmployeeID=p.EmployeeID;

-- 27. Top Performer in Each Department
WITH RankedEmployees AS
(
SELECT
e.Department,
e.Name,
p.ProductivityScore,
ROW_NUMBER() OVER(
PARTITION BY e.Department
ORDER BY p.ProductivityScore DESC
) RankNo
FROM Employee e
JOIN Performance p
ON e.EmployeeID=p.EmployeeID
)

SELECT *
FROM RankedEmployees
WHERE RankNo=1;

-- 28. Bottom Performer in Each Department
WITH RankedEmployees AS
(
SELECT
e.Department,
e.Name,
p.ProductivityScore,
ROW_NUMBER() OVER(
PARTITION BY e.Department
ORDER BY p.ProductivityScore ASC
) RankNo
FROM Employee e
JOIN Performance p
ON e.EmployeeID=p.EmployeeID
)

SELECT *
FROM RankedEmployees
WHERE RankNo=1;

-- 29. Salary Distribution by Department
SELECT
Department,
MIN(Salary) MinimumSalary,
AVG(Salary) AverageSalary,
MAX(Salary) MaximumSalary
FROM Employee
GROUP BY Department;

-- 30. Employees Eligible for Promotion
SELECT
e.EmployeeID,
e.Name,
e.Department,
p.ProductivityScore,
p.PerformanceRating,
a.Attendance
FROM Employee e
JOIN Performance p
ON e.EmployeeID=p.EmployeeID
JOIN Attendance a
ON e.EmployeeID=a.EmployeeID
WHERE
p.ProductivityScore>=85
AND p.PerformanceRating>=4
AND a.Attendance>=90;

--31. Average Leaves by Department
SELECT
e.Department,
AVG(a.Leaves) AvgLeaves
FROM Employee e
JOIN Attendance a
ON e.EmployeeID=a.EmployeeID
GROUP BY e.Department;

-- 32. Correlation-ready Export (Attendance vs Productivity)
SELECT
e.EmployeeID,
e.Name,
a.Attendance,
a.WorkingHours,
a.OvertimeHours,
p.ProductivityScore
FROM Employee e
JOIN Attendance a
ON e.EmployeeID=a.EmployeeID
JOIN Performance p
ON e.EmployeeID=p.EmployeeID;

-- 33. Monthly Productivity Trend (Simulated)
SELECT
DATENAME(MONTH, DATEADD(MONTH, (EmployeeID % 12), '2025-01-01')) AS MonthName,
AVG(ProductivityScore) AS AvgProductivity
FROM Performance
GROUP BY DATENAME(MONTH, DATEADD(MONTH, (EmployeeID % 12), '2025-01-01')),
         MONTH(DATEADD(MONTH, (EmployeeID % 12), '2025-01-01'))
ORDER BY MONTH(DATEADD(MONTH, (EmployeeID % 12), '2025-01-01'));


-- 34. Productivity Category Counts
SELECT
CASE
WHEN ProductivityScore>=90 THEN 'Excellent'
WHEN ProductivityScore>=75 THEN 'Good'
WHEN ProductivityScore>=60 THEN 'Average'
ELSE 'Poor'
END AS ProductivityCategory,
COUNT(*) AS EmployeeCount
FROM Performance
GROUP BY
CASE
WHEN ProductivityScore>=90 THEN 'Excellent'
WHEN ProductivityScore>=75 THEN 'Good'
WHEN ProductivityScore>=60 THEN 'Average'
ELSE 'Poor'
END
ORDER BY EmployeeCount DESC;

-- 35. Executive Summary View
SELECT
COUNT(e.EmployeeID) AS TotalEmployees,
ROUND(AVG(p.ProductivityScore),2) AS AvgProductivity,
ROUND(AVG(a.Attendance),2) AS AvgAttendance,
ROUND(AVG(e.Salary),2) AS AvgSalary,
ROUND(AVG(p.PerformanceRating),2) AS AvgPerformanceRating,
ROUND(AVG(a.WorkingHours),2) AS AvgWorkingHours,
ROUND(AVG(a.OvertimeHours),2) AS AvgOvertimeHours,
SUM(p.ProjectsCompleted) AS TotalProjectsCompleted,
SUM(p.TasksCompleted) AS TotalTasksCompleted,
SUM(CASE WHEN e.Promotion='Yes' THEN 1 ELSE 0 END) AS TotalPromotions
FROM Employee e
JOIN Attendance a
ON e.EmployeeID=a.EmployeeID
JOIN Performance p
ON e.EmployeeID=p.EmployeeID;