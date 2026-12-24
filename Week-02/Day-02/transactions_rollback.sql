BEGIN;

UPDATE employees
SET salary = 40000
WHERE employee_id = 1;

SELECT * FROM employees
WHERE employee_id = 1;

ROLLBACK;

BEGIN;

UPDATE employees
SET salary = 45000
WHERE employee_id = 1;

COMMIT;
