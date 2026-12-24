--Update Employee Salary
UPDATE employees
SET salary = 35000
WHERE employee_id = 1;
--Update Employee Email
UPDATE employees
SET email = 'arun.new@gmail.com'
WHERE employee_id = 1;
--Update Department Name
UPDATE departments
SET department_name = 'Human Resources'
WHERE department_id = 2;
--Delete an Employee Record
DELETE FROM employees
WHERE employee_id = 5;
--Verify Updated Employee Records
SELECT * FROM employees;
SELECT * FROM departments;
