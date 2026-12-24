from sqlalchemy import String, Integer, Float, Boolean, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base


class Department(Base):
    __tablename__ = "departments"

    department_id: Mapped[int] = mapped_column(
        Integer, primary_key=True
    )

    department_name: Mapped[str] = mapped_column(
        String(100), unique=True, nullable=False
    )

    employees: Mapped[list["Employee"]] = relationship(
        back_populates="department"
    )


class Employee(Base):
    __tablename__ = "employees"

    employee_id: Mapped[int] = mapped_column(
        Integer, primary_key=True
    )

    employee_name: Mapped[str] = mapped_column(
        String(100), nullable=False
    )

    email: Mapped[str] = mapped_column(
        String(150), unique=True, nullable=False
    )

    salary: Mapped[float] = mapped_column(
        Float, nullable=False
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean, default=True
    )

    department_id: Mapped[int] = mapped_column(
        ForeignKey("departments.department_id")
    )

    department: Mapped["Department"] = relationship(
        back_populates="employees"
    )
