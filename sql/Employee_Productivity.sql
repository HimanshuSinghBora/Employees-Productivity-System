-- Employee Productivity Analytics

--Step 1: Create Database
CREATE DATABASE EmployeeProductivityDB;
GO

USE EmployeeProductivityDB;
GO
-- Step 2: Create Normalized Tables
-- Employee Table
CREATE TABLE Employee
(
    EmployeeID INT PRIMARY KEY,
    Name VARCHAR(100) NOT NULL,
    Age INT CHECK (Age >= 18),
    Gender VARCHAR(10),
    Department VARCHAR(50),
    Education VARCHAR(50),
    Experience INT CHECK (Experience >= 0),
    Salary DECIMAL(12,2),
    Promotion VARCHAR(10)
);
-- Attendance Table
CREATE TABLE Attendance
(
    AttendanceID INT IDENTITY(1,1) PRIMARY KEY,
    EmployeeID INT,
    Attendance DECIMAL(5,2),
    Leaves INT,
    WorkingHours DECIMAL(5,2),
    OvertimeHours DECIMAL(5,2),

    CONSTRAINT FK_Attendance_Employee
    FOREIGN KEY(EmployeeID)
    REFERENCES Employee(EmployeeID)
);
-- Performance Table
CREATE TABLE Performance
(
    PerformanceID INT IDENTITY(1,1) PRIMARY KEY,
    EmployeeID INT,
    ProjectsCompleted INT,
    TasksCompleted INT,
    QualityScore DECIMAL(5,2),
    PerformanceRating DECIMAL(3,2),
    TrainingHours DECIMAL(5,2),
    ProductivityScore DECIMAL(6,2),

    CONSTRAINT FK_Performance_Employee
    FOREIGN KEY(EmployeeID)
    REFERENCES Employee(EmployeeID)
);
-- Step 3: Verify Tables
SELECT * FROM Employee;

SELECT * FROM Attendance;

SELECT * FROM Performance;
-- Step 4: Import CSV

-- Use SQL Server Import and Export Wizard.

-- Step 5: Useful Indexes
CREATE INDEX IX_Department
ON Employee(Department);

CREATE INDEX IX_Salary
ON Employee(Salary);

CREATE INDEX IX_Productivity
ON Performance(ProductivityScore);

CREATE INDEX IX_Attendance
ON Attendance(Attendance);
-- Step 6: Create View
GO
CREATE VIEW vwEmployeePerformance
AS
SELECT

e.EmployeeID,
e.Name,
e.Department,
e.Salary,

a.Attendance,
a.WorkingHours,
a.OvertimeHours,

p.ProjectsCompleted,
p.TasksCompleted,
p.QualityScore,
p.PerformanceRating,
p.TrainingHours,
p.ProductivityScore

FROM Employee e

JOIN Attendance a
ON e.EmployeeID=a.EmployeeID

JOIN Performance p
ON e.EmployeeID=p.EmployeeID;
GO
-- Step 7: Scalar Function
CREATE FUNCTION fn_ProductivityCategory
(
    @Score DECIMAL(6,2)
)

RETURNS VARCHAR(20)

AS
BEGIN

DECLARE @Category VARCHAR(20)

SET @Category=

CASE

WHEN @Score>=90 THEN 'Excellent'

WHEN @Score>=75 THEN 'Good'

WHEN @Score>=60 THEN 'Average'

ELSE 'Poor'

END

RETURN @Category

END;

GO

-- Example

SELECT
EmployeeID,
dbo.fn_ProductivityCategory(ProductivityScore)
FROM Performance;
GO
-- Step 8: Stored Procedure
CREATE PROCEDURE sp_DepartmentReport

@Department VARCHAR(50)

AS

BEGIN

SELECT

e.EmployeeID,

e.Name,

e.Department,

p.ProductivityScore,

p.PerformanceRating

FROM Employee e

JOIN Performance p

ON e.EmployeeID=p.EmployeeID

WHERE e.Department=@Department

END;

GO

--Example

EXEC sp_DepartmentReport 'IT';
-- Step 9: Common Table Expression (CTE)
WITH AvgDeptProductivity AS
(
SELECT

e.Department,

AVG(p.ProductivityScore) AvgScore

FROM Employee e

JOIN Performance p

ON e.EmployeeID=p.EmployeeID

GROUP BY e.Department

)

SELECT *

FROM AvgDeptProductivity

ORDER BY AvgScore DESC;
GO
-- Step 10: Window Functions
SELECT

EmployeeID,

ProductivityScore,

RANK() OVER
(
ORDER BY ProductivityScore DESC
) RankNo

FROM Performance;
GO
-- Step 11: Dense Rank
SELECT

EmployeeID,

ProductivityScore,

DENSE_RANK() OVER
(
ORDER BY ProductivityScore DESC
) DenseRank

FROM Performance;
GO
-- Step 12: Row Number
SELECT

EmployeeID,

Department,

ROW_NUMBER() OVER
(
PARTITION BY Department
ORDER BY Salary DESC
) RowNo

FROM Employee;
GO
-- Step 13: CASE WHEN
SELECT

EmployeeID,

Salary,

CASE

WHEN Salary>=90000 THEN 'High'

WHEN Salary>=60000 THEN 'Medium'

ELSE 'Low'

END SalaryCategory

FROM Employee;
GO
-- Step 14: Aggregate Functions
SELECT

AVG(Salary) AvgSalary,

MAX(Salary) HighestSalary,

MIN(Salary) LowestSalary,

COUNT(*) Employees

FROM Employee;
GO
-- Step 15: GROUP BY
SELECT

Department,

AVG(Salary) AvgSalary,

AVG(Experience) AvgExperience

FROM Employee

GROUP BY Department;
GO
-- Step 16: HAVING
SELECT

Department,

AVG(Salary) AvgSalary

FROM Employee

GROUP BY Department

HAVING AVG(Salary)>70000;
GO
-- Step 17: JOINS
SELECT

e.Name,

e.Department,

a.Attendance,

p.ProductivityScore

FROM Employee e

INNER JOIN Attendance a

ON e.EmployeeID=a.EmployeeID

INNER JOIN Performance p

ON e.EmployeeID=p.EmployeeID;
GO
-- Step 18: Transactions
BEGIN TRANSACTION;

UPDATE Employee

SET Salary=Salary+5000

WHERE Department='IT';

SELECT * FROM Employee
WHERE Department='IT';

COMMIT TRANSACTION;