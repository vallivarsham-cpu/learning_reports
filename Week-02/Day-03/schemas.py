from pydantic import BaseModel, Field, EmailStr


class EmployeeCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    email: str
    salary: float = Field(gt=0)
    department: str
