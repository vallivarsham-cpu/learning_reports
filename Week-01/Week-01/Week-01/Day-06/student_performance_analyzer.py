students = {}


def calculate_grade(average):
    if average >= 90:
        return "A"
    elif average >= 75:
        return "B"
    elif average >= 50:
        return "C"
    else:
        return "Fail"


def add_student():
    name = input("Enter student name: ").strip()

    if not name or name in students:
        print("Invalid or duplicate student name!")
        return

    marks = []

    for i in range(1, 4):
        try:
            mark = float(input(f"Enter subject {i} mark: "))

            if mark < 0 or mark > 100:
                print("Marks must be between 0 and 100.")
                return

            marks.append(mark)

        except ValueError:
            print("Enter valid marks.")
            return

    total = sum(marks)
    average = total / len(marks)

    students[name] = {
        "marks": marks,
        "total": total,
        "average": average,
        "grade": calculate_grade(average)
    }

    print("Student added successfully!")


def view_students():
    if not students:
        print("No student records found.")
        return

    for name, details in students.items():
        print("\nName:", name)
        print("Marks:", details["marks"])
        print("Total:", details["total"])
        print("Average:", round(details["average"], 2))
        print("Grade:", details["grade"])


def find_topper():
    if not students:
        print("No records available.")
        return

    topper = max(students, key=lambda name: students[name]["average"])

    print("Class Topper:", topper)
    print("Average:", students[topper]["average"])


def search_student():
    name = input("Enter student name: ").strip()

    if name in students:
        print(name, students[name])
    else:
        print("Student not found.")


while True:
    print("\n===== STUDENT PERFORMANCE ANALYZER =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Find Topper")
    print("4. Search Student")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        find_topper()
    elif choice == "4":
        search_student()
    elif choice == "5":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")
