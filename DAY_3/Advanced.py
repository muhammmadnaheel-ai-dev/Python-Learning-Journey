#   Question 1  Create a program that allows users to add, view, search, update, and delete student records using a JSON file.

import json
import os

FILE_NAME = "students.json"


def load_students():
    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)

    except json.JSONDecodeError:
        return []


def save_students(students):
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)


def add_student():
    students = load_students()

    student_id = input("Enter student ID: ")

    for student in students:
        if student["id"] == student_id:
            print("Student ID already exists!")
            return

    name = input("Enter student name: ")
    marks = float(input("Enter marks: "))

    students.append({
        "id": student_id,
        "name": name,
        "marks": marks
    })

    save_students(students)

    print("Student added successfully!")


def view_students():
    students = load_students()

    if not students:
        print("No student records found.")
        return

    for student in students:
        print(student)


def search_student():
    students = load_students()

    student_id = input("Enter student ID: ")

    for student in students:
        if student["id"] == student_id:
            print("Student Found:", student)
            return

    print("Student not found!")


def update_student():
    students = load_students()

    student_id = input("Enter student ID: ")

    for student in students:
        if student["id"] == student_id:

            student["name"] = input("Enter new name: ")
            student["marks"] = float(input("Enter new marks: "))

            save_students(students)

            print("Student updated successfully!")
            return

    print("Student not found!")


def delete_student():
    students = load_students()

    student_id = input("Enter student ID: ")

    for student in students:
        if student["id"] == student_id:
            students.remove(student)

            save_students(students)

            print("Student deleted successfully!")
            return

    print("Student not found!")


while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM =====")

    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    try:
        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            update_student()

        elif choice == "5":
            delete_student()

        elif choice == "6":
            print("Program Closed!")
            break

        else:
            print("Invalid choice!")

    except ValueError:
        print("Please enter valid marks.")

    except (PermissionError, OSError) as error:
        print("File error:", error)



# Question 2 Create a program that handles multiple exceptions, including "FileNotFoundError", "JSONDecodeError", "PermissionError", and "ValueError".


import json
import shutil
import os

FILE_NAME = "students.json"
BACKUP_FILE = "students_backup.json"


def backup_file():

    if os.path.exists(FILE_NAME):

        shutil.copy2(FILE_NAME, BACKUP_FILE)

        print("Backup created successfully!")

    else:
        print("Original file does not exist!")


def update_student():

    backup_file()

    with open(FILE_NAME, "r") as file:
        students = json.load(file)

    student_id = input("Enter student ID: ")

    for student in students:

        if student["id"] == student_id:

            student["name"] = input("Enter new name: ")

            student["marks"] = float(input("Enter new marks: "))

            with open(FILE_NAME, "w") as file:
                json.dump(students, file, indent=4)

            print("Student updated successfully!")
            return

    print("Student not found!")


try:
    update_student()

except FileNotFoundError:
    print("Student file not found!")

except json.JSONDecodeError:
    print("Invalid JSON data!")

except PermissionError:
    print("Permission denied!")

except ValueError:
    print("Please enter valid marks!")


#  Student Result Analyzer: Read student records from JSON and calculate:
   
#  Highest marks
#  Lowest marks
#  Average marks
#  Passed students
#  Failed students

import json 

with open("student.json", "r") as file:
    student = json.load(file)

marks= []

for student in student :

    marks.append(student["Markes"])

highest = max(marks)
lowest = min(marks)
average = sum(marks)/ len(marks)

passed = []
fail= []

for student in student:
    if student["markes"]>= 50:
        passed.append(student("name"))
    else:
        fail.append(student("name"))

print("Higrhest markes is :", highest)
print("lowest markes is :", lowest)
print("Averagew markes is :", average)
print("Passed Student is :", passed)
print("Fail Student is :", fail)



# Question 4 Create a program that handles multiple exceptions, including "FileNotFoundError", "JSONDecodeError", "PermissionError", and "ValueError".



import json

try:

    with open("students.json", "r") as file:

        students = json.load(file)

    marks = float(input("Enter new marks: "))

    if marks < 0 or marks > 100:
        raise ValueError("Marks must be between 0 and 100.")

    print("Student Data:", students)

    print("New Marks:", marks)


except FileNotFoundError:
    print("Error: File does not exist!")

except json.JSONDecodeError:
    print("Error: Invalid JSON format!")

except PermissionError:
    print("Error: You do not have permission to access this file!")

except ValueError as error:
    print("Value Error:", error)

except OSError as error:
    print("File System Error:", error)



# Question 5  Virtual Environment Setup: Create a virtual environment named "student_env", activate it, install a Python package, and generate a "requirements.txt" file.


import json

try:

    with open("students.json", "r") as file:

        students = json.load(file)

    marks = float(input("Enter new marks: "))

    if marks < 0 or marks > 100:
        raise ValueError("Marks must be between 0 and 100.")

    print("Student Data:", students)

    print("New Marks:", marks)


except FileNotFoundError:
    print("Error: File does not exist!")

except json.JSONDecodeError:
    print("Error: Invalid JSON format!")

except PermissionError:
    print("Error: You do not have permission to access this file!")

except ValueError as error:
    print("Value Error:", error)

except OSError as error:
    print("File System Error:", error)
