from fastapi import FastAPI
from schemas import EmployeeCreate

app = FastAPI(title="Employee Management API")


@app.get("/")
def home():
    return {"message": "Welcome to Employee Management API"}


@app.post("/employees", status_code=201)
def create_employee(employee: EmployeeCreate):
    return {
        "message": "Employee created successfully",
        "employee": employee
    }


@app.get("/employees/{employee_id}")
def get_employee(employee_id: int):
    return {
        "employee_id": employee_id,
        "message": "Employee details requested"
    }


@app.get("/employees")
def list_employees(department: str = "All"):
    return {
        "department": department,
        "message": "Employee list requested"
    }
