-- Create an index on employee salary

CREATE INDEX idx_employee_salary
ON employees(salary);


-- Create an index on department ID

CREATE INDEX idx_employee_department
ON employees(department_id);


-- Search employees by salary

EXPLAIN
SELECT *
FROM employees
WHERE salary > 25000;


-- Analyse query performance

EXPLAIN ANALYZE
SELECT *
FROM employees
WHERE department_id = 1;


-- Display indexes

SELECT *
FROM pg_indexes
WHERE tablename = 'employees';
