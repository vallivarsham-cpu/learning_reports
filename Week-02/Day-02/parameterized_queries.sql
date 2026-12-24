PREPARE employee_search (INTEGER) AS
SELECT *
FROM employees
WHERE employee_id = $1;

EXECUTE employee_search(1);

EXECUTE employee_search(2);

PREPARE department_search (INTEGER) AS
SELECT *
FROM employees
WHERE department_id = $1;

EXECUTE department_search(1);

DEALLOCATE employee_search;
DEALLOCATE department_search;
