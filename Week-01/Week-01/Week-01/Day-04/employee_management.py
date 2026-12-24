# Employee Management System

class Department:
    def __init__(self, department_name):
        self.department_name = department_name


class Employee:
    def __init__(self, emp_id, name, salary, department):
        self.emp_id = emp_id
        self.name = name
        self.salary = salary
        self.department = department

    def display_details(self):
        print("\n----- Employee Details -----")
        print("Employee ID:", self.emp_id)
        print("Name:", self.name)
        print("Salary: ₹", self.salary)
        print("Department:", self.department.department_name)


class EmployeeManagement:
    def __init__(self):
        self.employees = []

    def add_employee(self):
        emp_id = input("Enter Employee ID: ")
        name = input("Enter Employee Name: ")
        salary = float(input("Enter Salary: "))
        department_name = input("Enter Department: ")

        if salary <= 0:
            print("Enter a valid salary.")
            return

        for employee in self.employees:
            if employee.emp_id == emp_id:
                print("Employee ID already exists.")
                return

        department = Department(department_name)

        employee = Employee(
            emp_id, name, salary, department
        )

        self.employees.append(employee)
        print("Employee added successfully!")

    def view_employees(self):
        if not self.employees:
            print("No employee records found.")
        else:
            for employee in self.employees:
                employee.display_details()

    def search_employee(self):
        emp_id = input("Enter Employee ID to search: ")

        for employee in self.employees:
            if employee.emp_id == emp_id:
                employee.display_details()
                return

        print("Employee not found.")


management = EmployeeManagement()

while True:
    print("\n===== EMPLOYEE MANAGEMENT SYSTEM =====")
    print("1. Add Employee")
    print("2. View Employees")
    print("3. Search Employee")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        management.add_employee()

    elif choice == "2":
        management.view_employees()

    elif choice == "3":
        management.search_employee()

    elif choice == "4":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")
