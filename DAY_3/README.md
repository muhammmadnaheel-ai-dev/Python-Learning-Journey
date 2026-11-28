# Day 3: Python Fundamentals – Strings, Files, JSON, Exceptions & Modules

## 📌 Overview

Day 3 focuses on important Python fundamentals used in real-world software development.

In this day, we will learn string manipulation, string slicing, file handling, JSON data management, exception handling, modules and imports, and virtual environments.

These concepts are essential for backend development, automation, API development, data processing, and building production-level Python applications.

---

# 📚 Topics Covered

1. String Manipulation
2. String Slicing
3. File Handling
4. JSON
5. Exception Handling
6. Modules and Imports
7. Virtual Environment (venv)

---

# 1. String Manipulation

## What is String Manipulation?

String manipulation means working with text data by modifying, searching, extracting, or analyzing strings.

Strings are commonly used in user input, application forms, authentication systems, search functionality, and data processing.

### Example 1: String Methods

```python
text = "python programming"

print(text.upper())
print(text.lower())
print(text.title())
print(text.capitalize())
print(text.replace("python", "Java"))
```

### Output

```text
PYTHON PROGRAMMING
python programming
Python Programming
Python programming
Java programming
```

### Example 2: String Length

```python
name = "Muhammad Naheel"

print("Length:", len(name))
```

### Example 3: Remove Extra Spaces

```python
username = "  naheel  "

print(username.strip())
```

### Important String Methods

| Method | Description |
|---|---|
| `upper()` | Converts text to uppercase |
| `lower()` | Converts text to lowercase |
| `title()` | Capitalizes each word |
| `capitalize()` | Capitalizes first character |
| `strip()` | Removes spaces from both ends |
| `replace()` | Replaces text |
| `split()` | Converts string into a list |
| `join()` | Joins list elements into a string |
| `find()` | Finds a substring |
| `count()` | Counts occurrences |
| `startswith()` | Checks starting characters |
| `endswith()` | Checks ending characters |

### Real-World Applications

- Username validation in registration systems.
- Searching products on e-commerce websites.
- Cleaning customer information.
- Processing text in AI applications.
- Formatting user information in reports.

---

# 2. String Slicing

## What is String Slicing?

String slicing is used to extract a specific portion of a string.

### Syntax

```python
string[start:end:step]
```

- `start`: Starting index.
- `end`: Ending index (not included).
- `step`: Number of positions to move.

### Example 1: Basic Slicing

```python
text = "Python Programming"

print(text[0:6])
print(text[7:18])
print(text[:6])
print(text[7:])
```

### Output

```text
Python
Programming
Python
Programming
```

### Example 2: Negative Indexing

```python
text = "Python"

print(text[-1])
print(text[-2])
print(text[-3:])
```

### Output

```text
n
o
hon
```

### Example 3: Reverse a String

```python
text = "Python"

print(text[::-1])
```

### Output

```text
nohtyP
```

### Real-World Applications

- Extracting portions of text.
- Formatting phone numbers.
- Processing identification numbers.
- Reversing strings.
- Extracting specific data from records.

---

# 3. File Handling

## What is File Handling?

File handling allows Python programs to create, read, write, update, and delete files.

It is useful when data needs to be stored permanently instead of disappearing when a program closes.

### File Opening Syntax

```python
file = open("student.txt", "r")
```

### File Modes

| Mode | Description |
|---|---|
| `r` | Read an existing file |
| `w` | Write data and overwrite existing content |
| `a` | Append data without deleting existing content |
| `x` | Create a new file; raises an error if it exists |
| `r+` | Read and write |
| `rb` | Read binary files |
| `wb` | Write binary files |

### Example 1: Write a File

```python
with open("student.txt", "w") as file:
    file.write("Name: Muhammad Naheel\n")
    file.write("Age: 20\n")
    file.write("University: CUI\n")
```

### Example 2: Read a File

```python
with open("student.txt", "r") as file:
    content = file.read()

print(content)
```

### Example 3: Append Data

```python
with open("student.txt", "a") as file:
    file.write("Department: Artificial Intelligence\n")
```

### Example 4: Read Line by Line

```python
with open("student.txt", "r") as file:
    for line in file:
        print(line.strip())
```

### Important File Methods

| Method | Description |
|---|---|
| `read()` | Reads the complete file |
| `readline()` | Reads one line |
| `readlines()` | Returns all lines as a list |
| `write()` | Writes text into a file |
| `writelines()` | Writes multiple strings |
| `close()` | Closes a file |
| `seek()` | Changes the file position |
| `tell()` | Returns the current file position |

### Why Use `with open()`?

The `with` statement automatically closes the file after completing the operation.

It is safer and recommended for professional Python development.

### Real-World Applications

- Saving application logs.
- Generating PDF and text reports.
- Reading configuration files.
- Storing user information.
- Processing uploaded files.
- Maintaining application records.

---

# 4. JSON (JavaScript Object Notation)

## What is JSON?

JSON stands for JavaScript Object Notation.

It is a lightweight data format used to store and exchange information between applications.

Python supports JSON through its built-in `json` module.

### Python Dictionary vs JSON

Python Dictionary:

```python
student = {
    "name": "Naheel",
    "age": 20,
    "marks": 90
}
```

JSON:

```json
{
    "name": "Naheel",
    "age": 20,
    "marks": 90
}
```

### Example 1: Dictionary to JSON String

```python
import json

student = {
    "name": "Naheel",
    "age": 20,
    "department": "AI"
}

json_data = json.dumps(student, indent=4)

print(json_data)
```

### Example 2: JSON String to Dictionary

```python
import json

json_data = '{"name": "Naheel", "age": 20}'

student = json.loads(json_data)

print(student["name"])
print(student["age"])
```

### Example 3: Save Data into a JSON File

```python
import json

student = {
    "name": "Naheel",
    "age": 20,
    "marks": 90
}

with open("student.json", "w") as file:
    json.dump(student, file, indent=4)
```

### Example 4: Read Data from JSON File

```python
import json

with open("student.json", "r") as file:
    student = json.load(file)

print(student)
```

### Important JSON Functions

| Function | Description |
|---|---|
| `json.dumps()` | Converts Python data into a JSON string |
| `json.loads()` | Converts JSON string into Python data |
| `json.dump()` | Writes Python data into a JSON file |
| `json.load()` | Reads JSON data from a file |

### Python and JSON Data Types

| Python | JSON |
|---|---|
| `dict` | Object |
| `list` | Array |
| `str` | String |
| `int` | Number |
| `float` | Number |
| `True` | true |
| `False` | false |
| `None` | null |

### Real-World Applications

- REST API communication.
- Web application data exchange.
- Configuration management.
- Saving user preferences.
- AI application responses.
- Storing structured application records.

---

# 5. Exception Handling

## What is Exception Handling?

Exception handling is a mechanism used to handle runtime errors without unexpectedly terminating a program.

It helps developers build reliable and user-friendly applications.

### Common Exception Types

| Exception | Description |
|---|---|
| `ValueError` | Invalid value |
| `TypeError` | Incorrect data type operation |
| `ZeroDivisionError` | Division by zero |
| `FileNotFoundError` | File does not exist |
| `IndexError` | Invalid list index |
| `KeyError` | Dictionary key does not exist |
| `NameError` | Variable is not defined |
| `ImportError` | Import operation fails |
| `PermissionError` | Access permission denied |
| `JSONDecodeError` | Invalid JSON data |

### Example 1: Try and Except

```python
try:
    number = int(input("Enter a number: "))
    print(number)

except ValueError:
    print("Please enter a valid number.")
```

### Example 2: Multiple Exceptions

```python
try:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    result = num1 / num2

    print("Result:", result)

except ValueError:
    print("Invalid number!")

except ZeroDivisionError:
    print("Cannot divide by zero!")
```

### Example 3: Try, Except, Else and Finally

```python
try:
    number = int(input("Enter a number: "))

except ValueError:
    print("Invalid input!")

else:
    print("Your number is:", number)

finally:
    print("Program execution completed.")
```

### Example 4: Raising Custom Errors

```python
age = int(input("Enter your age: "))

if age < 18:
    raise ValueError("Age must be 18 or above.")

print("Access granted!")
```

### Real-World Applications

- Validating registration forms.
- Handling payment failures.
- Managing database connection errors.
- Handling missing files.
- Processing invalid API responses.
- Preventing application crashes.

---

# 6. Modules and Imports

## What is a Module?

A module is a Python file containing reusable code such as functions, variables, and classes.

Modules help developers organize large projects into smaller files.

### Example 1: Import Built-in Module

```python
import math

print(math.sqrt(25))
print(math.factorial(5))
print(math.pi)
```

### Example 2: Import Specific Functions

```python
from math import sqrt, factorial

print(sqrt(64))
print(factorial(5))
```

### Example 3: Create Your Own Module

Project Structure:

```text
Calculator/
│
├── calculator.py
│
└── main.py
```

**calculator.py**

```python
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Cannot divide by zero"

    return a / b
```

**main.py**

```python
import calculator

print(calculator.add(10, 5))
print(calculator.subtract(10, 5))
print(calculator.multiply(10, 5))
print(calculator.divide(10, 5))
```

### Example 4: Import with Alias

```python
import math as m

print(m.sqrt(100))
```

### Common Built-in Modules

| Module | Purpose |
|---|---|
| `math` | Mathematical operations |
| `random` | Random values |
| `datetime` | Date and time |
| `os` | Operating system operations |
| `sys` | Python interpreter operations |
| `json` | JSON data processing |
| `shutil` | File and directory operations |
| `pathlib` | File system paths |
| `collections` | Specialized data structures |

### Module vs Package

- Module: A single Python file.
- Package: A collection of related Python modules organized in a directory.

### Real-World Applications

- Organizing backend applications.
- Creating reusable utility functions.
- Separating database logic.
- Building authentication modules.
- Managing application configuration.
- Developing scalable software.

---

# 7. Virtual Environment (venv)

## What is a Virtual Environment?

A virtual environment is an isolated Python environment that allows each project to maintain its own installed packages and dependencies.

It prevents package conflicts between different projects.

### Why Use Virtual Environments?

Imagine:

- Project A requires Django 4.
- Project B requires Django 5.

Installing both versions globally can cause conflicts.

Virtual environments allow each project to use its own dependencies.

### Step 1: Create Project Folder

```bash
mkdir StudentProject

cd StudentProject
```

### Step 2: Create Virtual Environment

```bash
python -m venv student_env
```

### Step 3: Activate Virtual Environment

Windows CMD:

```bash
student_env\Scripts\activate
```

Windows PowerShell:

```powershell
.\student_env\Scripts\Activate.ps1
```

### Step 4: Install a Python Package

```bash
pip install requests
```

### Step 5: Check Installed Packages

```bash
pip list
```

### Step 6: Generate requirements.txt

```bash
pip freeze > requirements.txt
```

### Step 7: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 8: Deactivate Environment

```bash
deactivate
```

### Project Structure

```text
StudentProject/
│
├── student_env/
│
├── main.py
│
└── requirements.txt
```

### Real-World Applications

- Django development.
- Flask development.
- FastAPI applications.
- Machine learning projects.
- Team collaboration.
- Production deployment.
- Dependency management.

**Important:** Do not normally upload your virtual environment folder to GitHub. Add `student_env/` to `.gitignore` and share `requirements.txt` instead.

---

# 🏢 Industry-Level Applications

The following examples show how Day 3 concepts are used in real software companies.

| Python Concept | Industry-Level Application |
|---|---|
| String Manipulation | User input validation and text processing |
| String Slicing | Data extraction and text formatting |
| File Handling | Application logs and report generation |
| JSON | REST APIs and data exchange |
| Exception Handling | Backend error management |
| Modules | Reusable software architecture |
| Virtual Environment | Project dependency isolation |
| JSON + File Handling | Configuration and record management |
| Exception + File Handling | Reliable file processing |
| Modules + OOP | Scalable application architecture |

---

# 💼 Production-Level Project Examples

## 1. Student Management System

**Technologies:** Python, JSON, File Handling, Exception Handling.

Features:
- Add student records.
- View student information.
- Search students.
- Update student records.
- Delete student records.
- Store data permanently in JSON.

## 2. Automatic Backup System

**Technologies:** Python, `os`, `shutil`, JSON.

Features:
- Create automatic backup copies.
- Preserve existing data.
- Restore previous records.
- Handle missing files.

## 3. Log Management System

**Technologies:** Python, File Handling, String Manipulation.

Features:
- Store application logs.
- Track errors.
- Record timestamps.
- Search logs.
- Analyze application activity.

## 4. REST API Data Processor

**Technologies:** Python, JSON, Requests, Exception Handling.

Features:
- Send HTTP requests.
- Receive JSON responses.
- Extract required information.
- Handle API errors.
- Process application data.

---

# 📝 Practice Tasks

## 🟢 Level 1: Basic

1. String Reversal: Take a string from the user and print it in reverse order using slicing.
2. Vowel Counter: Count the number of vowels in a given string.
3. Palindrome Checker: Check whether a given word is a palindrome.
4. File Handling: Create a `student.txt` file, write student information, and read it.
5. JSON Basics: Create a student dictionary and convert it into a JSON string.

## 🟡 Level 2: Intermediate

1. Word Frequency Counter: Count how many times each word appears in a sentence.
2. File Append: Add new student information to an existing text file.
3. Student Data in JSON: Save multiple student records in a JSON file and read them back.
4. Exception Handling: Perform division and handle `ZeroDivisionError` and `ValueError`.
5. Module Creation: Create a calculator module with addition, subtraction, multiplication, and division functions.

## 🔴 Level 3: Advanced

1. Student Record Management: Build a CRUD system using JSON.
2. Automatic Backup System: Create a backup before updating JSON records.
3. Student Result Analyzer: Calculate highest marks, lowest marks, average, passed students, and failed students.
4. Robust File Handling: Handle `FileNotFoundError`, `JSONDecodeError`, `PermissionError`, and `ValueError`.
5. Virtual Environment Setup: Create `student_env`, install a package, and generate `requirements.txt`.

---

# 🎯 Day 3 Learning Outcomes

After completing Day 3, you should be able to:

- Manipulate and process Python strings.
- Extract information using string slicing.
- Create, read, write, and append files.
- Store and retrieve structured data using JSON.
- Handle runtime errors using exception handling.
- Create and import custom Python modules.
- Understand built-in Python modules.
- Create and manage virtual environments.
- Build basic file-based management systems.
- Understand how these concepts are used in professional software development.

---

# 🚀 Next Step

**Day 4: Introduction to Object-Oriented Programming (OOP)**

Upcoming Topics:

- Classes and Objects
- Constructors (`__init__`)
- Instance and Class Attributes
- Methods
- `self` Keyword

**Goal:** Learn how to organize Python code using classes and objects and prepare for building larger, reusable software applications.

---

⭐ Keep Practicing | Keep Building | Keep Learning Python