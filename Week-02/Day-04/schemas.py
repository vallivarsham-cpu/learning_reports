from pydantic import BaseModel, Field, EmailStr


class EmployeeCreate(BaseModel):
    employee_name: str = Field(min_length=2)
    email: EmailStr
    salary: float = Field(gt=0)
    department_id: int


class EmployeeUpdate(BaseModel):
    employee_name: str | None = None
    salary: float | None = Field(default=None, gt=0)


class EmployeeResponse(BaseModel):
    employee_id: int
    employee_name: str
    email: str
    salary: float
    is_active: bool
    department_id: int

    model_config = {"from_attributes": True}


class DepartmentCreate(BaseModel):
    department_name: str = Field(min_length=2)


class DepartmentResponse(BaseModel):
    department_id: int
    department_name: str

    model_config = {"from_attributes": True}
