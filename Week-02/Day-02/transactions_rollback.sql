-- Start a transaction

BEGIN;

-- Update employee salary

UPDATE employees
SET salary = 40000
WHERE employee_id = 1;

-- Check updated salary

SELECT * FROM employees
WHERE employee_id = 1;

-- Undo the changes

ROLLBACK;


-- Start another transaction

BEGIN;

UPDATE employees
SET salary = 45000
WHERE employee_id = 1;

-- Save the changes permanently

COMMIT;
