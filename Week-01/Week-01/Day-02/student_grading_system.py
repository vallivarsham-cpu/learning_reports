# Student Grading System

students = {}
unique_names = set()

subjects = ("Tamil", "English", "Maths")

while True:
    print("\n===== STUDENT GRADING SYSTEM =====")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter student name: ").strip()

        if not name:
            print("Name cannot be empty.")

        elif name in unique_names:
            print("Student already exists.")

        else:
            marks = []
            valid = True

            for subject in subjects:
                try:
                    mark = float(input(f"Enter {subject} mark: "))

                    if mark < 0 or mark > 100:
                        print("Marks must be between 0 and 100.")
                        valid = False
                        break

                    marks.append(mark)

                except ValueError:
                    print("Please enter a valid number.")
                    valid = False
                    break

            if valid:
                students[name] = marks
                unique_names.add(name)
                print("Student added successfully!")

    elif choice == "2":
        if not students:
            print("No student records found.")

        else:
            for name, marks in students.items():
                total = sum(marks)
                average = total / len(marks)

                if average >= 90:
                    grade = "A"
                elif average >= 75:
                    grade = "B"
                elif average >= 50:
                    grade = "C"
                else:
                    grade = "Fail"

                print("\nStudent:", name)
                print("Marks:", marks)
                print("Total:", total)
                print("Average:", round(average, 2))
                print("Grade:", grade)

    elif choice == "3":
        name = input("Enter student name: ").strip()

        if name in students:
            print("Student found:", name)
            print("Marks:", students[name])
        else:
            print("Student not found.")

    elif choice == "4":
        print("Thank you!")
        break

    else:
        print("Invalid choice. Try again.")
