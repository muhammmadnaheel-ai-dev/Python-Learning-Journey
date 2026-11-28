# Question 1 Create a function that removes duplicates, removes empty values, and sorts a list of names.
def clean_names(names):
    clean_list = []

    for name in names:
        name = name.strip()

        if name != "" and name not in clean_list:
            clean_list.append(name)

    clean_list.sort()

    return clean_list


my_names = input("Enter names separated by commas: ").split(",")

result = clean_names(my_names)

print("Cleaned Names:", result)


# Question 2 tore employee information in a dictionary and create functions to add, update, delete, and display employees.
employees - {}

employees = {}


def add_employee(emp_id, name, salary):
    employees[emp_id] = {
        "name": name,
        "salary": salary
    }
    print("Employee Added Successfully!")


def update_employee(emp_id, salary):
    if emp_id in employees:
        employees[emp_id]["salary"] = salary
        print("Employee Updated Successfully!")
    else:
        print("Employee Not Found!")


def delete_employee(emp_id):
    if emp_id in employees:
        del employees[emp_id]
        print("Employee Deleted Successfully!")
    else:
        print("Employee Not Found!")


def display_employees():
    for emp_id, details in employees.items():
        print("ID:", emp_id)
        print("Name:", details["name"])
        print("Salary:", details["salary"])
        print("------------------")


add_employee(101, "Ali", 50000)
add_employee(102, "Ahmed", 60000)

display_employees()

update_employee(101, 55000)

delete_employee(102)

display_employees()


# Question 3 Generate a summary containing total marks, average, highest marks, and lowest marks for multiple students.
def student_result(students):
    for name, marks in students.items():

        total = sum(marks)
        average = total / len(marks)
        highest = max(marks)
        lowest = min(marks)

        print("\nStudent Name:", name)
        print("Total Marks:", total)
        print("Average Marks:", average)
        print("Highest Marks:", highest)
        print("Lowest Marks:", lowest)


students = {
    "Ali": [80, 85, 90],
    "Ahmed": [70, 75, 80],
    "Sara": [90, 95, 100]
}

student_result(students)


# Question 4 Count the frequency of each word in a paragraph and display the most frequently used word.
def word_analyzer(paragraph):
    words = paragraph.lower().split()

    word_count = {}

    for word in words:
        word = word.strip(".,!?")

        if word in word_count:
            word_count[word] += 1
        else:
            word_count[word] = 1

    most_common = max(word_count, key=word_count.get)

    print("Word Frequency:", word_count)
    print("Most Used Word:", most_common)
    print("Frequency:", word_count[most_common])


paragraph = input("Enter a paragraph: ")

word_analyzer(paragraph)


# Question 5 Sort a list of dictionaries containing student names and marks according to marks in descending order.

def sort_students(students):
    return sorted(students, key=lambda student: student["marks"], reverse=True)


students = [
    {"name": "Ali", "marks": 85},
    {"name": "Ahmed", "marks": 95},
    {"name": "Sara", "marks": 90},
    {"name": "Naheel", "marks": 80}
]

result = sort_students(students)

for student in result:
    print(student["name"], ":", student["marks"])