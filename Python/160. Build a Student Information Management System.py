# 160. Build a Student Information Management System

students = {}

while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    # 1. Add Student
    if choice == "1":
        student_id = input("Enter student ID: ")

        if student_id in students:
            print("Student ID already exists!")
        else:
            name = input("Enter student name: ")
            age = input("Enter student age: ")
            department = input("Enter department: ")

            students[student_id] = {
                "name": name,
                "age": age,
                "department": department
            }

            print("Student added successfully!")

    # 2. View All Students
    elif choice == "2":
        if not students:
            print("No student records found.")
        else:
            for student_id, info in students.items():
                print("\nStudent ID:", student_id)
                print("Name:", info["name"])
                print("Age:", info["age"])
                print("Department:", info["department"])

    # 3. Search Student
    elif choice == "3":
        student_id = input("Enter student ID to search: ")

        if student_id in students:
            print("Name:", students[student_id]["name"])
            print("Age:", students[student_id]["age"])
            print("Department:", students[student_id]["department"])
        else:
            print("Student not found!")

    # 4. Update Student
    elif choice == "4":
        student_id = input("Enter student ID to update: ")

        if student_id in students:
            name = input("Enter new name: ")
            age = input("Enter new age: ")
            department = input("Enter new department: ")

            students[student_id]["name"] = name
            students[student_id]["age"] = age
            students[student_id]["department"] = department

            print("Student information updated!")
        else:
            print("Student not found!")

    # 5. Delete Student
    elif choice == "5":
        student_id = input("Enter student ID to delete: ")

        if student_id in students:
            students.pop(student_id)
            print("Student deleted successfully!")
        else:
            print("Student not found!")

    # 6. Exit
    elif choice == "6":
        print("Thank you for using Student Management System!")
        break

    else:
        print("Invalid choice! Please try again.")