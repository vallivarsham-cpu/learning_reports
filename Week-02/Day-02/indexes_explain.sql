CREATE INDEX idx_employee_salary
ON employees(salary);

CREATE INDEX idx_employee_department
ON employees(department_id);

EXPLAIN
SELECT *
FROM employees
WHERE salary > 25000;

EXPLAIN ANALYZE
SELECT *
FROM employees
WHERE department_id = 1;

SELECT *
FROM pg_indexes
WHERE tablename = 'employees';
