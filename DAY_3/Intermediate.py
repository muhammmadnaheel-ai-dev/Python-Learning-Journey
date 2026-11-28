# Question 1  Take a sentence from the user and count how many times each word appears.

sentence = input("Enter a sentence: ")

words = sentence.lower().split()

frequency = {}

for word in words:
    if word in frequency:
        frequency[word] += 1
    else:
        frequency[word] = 1

print("Word Frequency:")

for word, count in frequency.items():
    print(word, ":", count)

# Question 2  Create a program that adds new student information to an existing text file without deleting previous data.

name = input("Enter student name: ")
age = input("Enter student age: ")
university = input("Enter university: ")

with open("student.txt", "a") as file:
    file.write(f"Name: {name}\n")
    file.write(f"Age: {age}\n")
    file.write(f"University: {university}\n")
    file.write("------------------\n")

print("Student information added successfully!")

with open("student.txt", "r") as file:
    print(file.read())




# Questipn 3 Exception Handling: Take two numbers from the user, perform division, and handle "ZeroDivisionError" and "ValueError".

import json

students = [
    {
       "name": "Ali",
        "registration": "SP24-BS-001",
        "marks": 85
    },
    {
        "name": "Ahmed",
        "registration": "SP24-BS-002",
        "marks": 90
    },
     {
        "name": "Sara",
        "registration": "SP24-BS-003",
        "marks": 95
    }


]

with open("students.json", "w") as file:
    json.dump(students, file, indent=4)

print("Student data saved successfully!")

with open("students.json", "r") as file:
    data = json.load(file)

print("\nStudent Records:")

for student in data:
    print(student)



#   Question 4  Take two numbers from the user, perform division, and handle "ZeroDivisionError" and "ValueError".

try:
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    result = num1 / num2

    print("Result:", result)

except ZeroDivisionError:
    print("Error: Cannot divide by zero.")

except ValueError:
    print("Error: Please enter valid numbers.")



#   Questipn 5 Create a module named "calculator.py" containing functions for addition, subtraction, multiplication, and division. Import and use these functions in another Python file.
import calculator

num1 = 20
num2 = 10

print("Addition:", calculator.add(num1, num2))

print("Subtraction:", calculator.subtract(num1, num2))

print("Multiplication:", calculator.multiply(num1, num2))

print("Division:", calculator.divide(num1, num2))





