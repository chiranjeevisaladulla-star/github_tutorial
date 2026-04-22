import os

FILE = "students.txt"

def add_student():
    name = input("Enter student name: ")
    age = input("Enter age: ")
    course = input("Enter course: ")

    with open(FILE, "a") as f:
        f.write(f"{name},{age},{course}\n")

    print("Student added successfully!\n")

def view_students():
    if not os.path.exists(FILE):
        print("No students found.\n")
        return

    with open(FILE, "r") as f:
        students = f.readlines()

    print("\n--- Student List ---")
    for s in students:
        print(s.strip())
    print()

def search_student():
    name = input("Enter name to search: ")

    found = False
    with open(FILE, "r") as f:
        for line in f:
            if name.lower() in line.lower():
                print("Found:", line.strip())
                found = True

    if not found:
        print("Student not found.\n")

def delete_student():
    name = input("Enter name to delete: ")

    if not os.path.exists(FILE):
        print("No data found.\n")
        return

    with open(FILE, "r") as f:
        lines = f.readlines()

    with open(FILE, "w") as f:
        for line in lines:
            if name.lower() not in line.lower():
                f.write(line)

    print("Student deleted (if existed).\n")

def menu():
    while True:
        print("===== Student Management System =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice!\n")

menu()