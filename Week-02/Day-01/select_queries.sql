SELECT * FROM departments;
SELECT * FROM employees;
Display Employee Names and Salaries
SELECT employee_name, salary
FROM employees;
Display Employees with Salary Greater Than 28000
SELECT *
FROM employees
WHERE salary > 28000;
Display Employees in Ascending Order of Salary
SELECT *
FROM employees
ORDER BY salary ASC;
Display Employees in Descending Order of Salary
SELECT *
FROM employees
ORDER BY salary DESC;
SELECT *
FROM employees
WHERE is_active = TRUE;
