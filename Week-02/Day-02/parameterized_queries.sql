-- Prepare a query using employee ID

PREPARE employee_search (INTEGER) AS
SELECT *
FROM employees
WHERE employee_id = $1;


-- Execute query with employee ID 1

EXECUTE employee_search(1);


-- Execute query with employee ID 2

EXECUTE employee_search(2);


-- Prepare a query using department ID

PREPARE department_search (INTEGER) AS
SELECT *
FROM employees
WHERE department_id = $1;


-- Execute query

EXECUTE department_search(1);


-- Remove prepared queries

DEALLOCATE employee_search;
DEALLOCATE department_search;
