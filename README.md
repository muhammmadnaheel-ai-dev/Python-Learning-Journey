# Python Programming & OOP -- Complete Learning Notes

A beginner-friendly guide to Python fundamentals, data structures,
functions, file handling, and Object-Oriented Programming (OOP). Each
topic includes a simple explanation and a real-world example showing
where it is useful.

------------------------------------------------------------------------

## Table of Contents

1.  [Python Overview](#1-python-overview)
2.  [Variables and Data Types](#2-variables-and-data-types)
3.  [Input, Output, and Type Casting](#3-input-output-and-type-casting)
4.  [Operators](#4-operators)
5.  [Conditions](#5-conditions)
6.  [Loops](#6-loops)
7.  [Strings and String Methods](#7-strings-and-string-methods)
8.  [String Slicing](#8-string-slicing)
9.  [Lists](#9-lists)
10. [Tuples](#10-tuples)
11. [Sets](#11-sets)
12. [Dictionaries](#12-dictionaries)
13. [Sorting](#13-sorting)
14. [Functions](#14-functions)
15. [Scope: Local and Global
    Variables](#15-scope-local-and-global-variables)
16. [`*args` and `**kwargs`](#16-args-and-kwargs)
17. [Lambda, map, filter, and
    Comprehensions](#17-lambda-map-filter-and-comprehensions)
18. [Exception Handling](#18-exception-handling)
19. [File Handling](#19-file-handling)
20. [JSON](#20-json)
21. [Modules, Imports, and Virtual
    Environments](#21-modules-imports-and-virtual-environments)
22. [Introduction to OOP](#22-introduction-to-oop)
23. [Classes, Objects, Constructors, and
    self](#23-classes-objects-constructors-and-self)
24. [Attributes and Methods](#24-attributes-and-methods)
25. [Encapsulation and Access
    Conventions](#25-encapsulation-and-access-conventions)
26. [Inheritance](#26-inheritance)
27. [Polymorphism and Method
    Overriding](#27-polymorphism-and-method-overriding)
28. [Abstraction](#28-abstraction)
29. [Instance, Class, and Static
    Methods](#29-instance-class-and-static-methods)
30. [`super()`](#30-super)
31. [Putting OOP Concepts Together](#31-putting-oop-concepts-together)
32. [Suggested Practice Projects](#32-suggested-practice-projects)
33. [Daily Practice Checklist](#33-daily-practice-checklist)

------------------------------------------------------------------------

 # 1. Python Overview

Python is a high-level programming language used to build websites,
automate tasks, analyze data, create AI/ML applications, and develop
software.

# Real-world uses: - Automating repetitive office tasks. - Analyzing
sales and student result data. - Building the backend of web
applications. - Creating chatbots and AI tools. - Reading, processing,
and saving files.

------------------------------------------------------------------------

# 2. Variables and Data Types

A variable stores a value so a program can use it later.

``` python
student_name = "Ali"
age = 20
percentage = 87.5
is_enrolled = True
```

Common data types:

  Type      Example             Meaning
  --------- ------------------- ----------------------------------
  `int`     `25`                Whole number
  `float`   `87.5`              Decimal number
  `str`     `"Python"`          Text
  `bool`    `True`              True or false
  `list`    `[10, 20, 30]`      Ordered, changeable collection
  `tuple`   `(10, 20, 30)`      Ordered, unchangeable collection
  `set`     `{10, 20, 30}`      Collection of unique values
  `dict`    `{"name": "Ali"}`   Key-value information

**Real-world example:** A student management application stores a
student's name (`str`), age (`int`), percentage (`float`), and
enrollment status (`bool`).

Use `type()` to inspect a value's type:

``` python
print(type(age))
```

------------------------------------------------------------------------

## 3. Input, Output, and Type Casting

-   `input()` receives information from the user. It returns text
    (`str`).
-   `print()` displays information.
-   Type casting converts a value from one data type to another.

``` python
age = int(input("Enter your age: "))
print("Next year you will be", age + 1)
```

Common conversions: `int()`, `float()`, `str()`, and `bool()`.

**Real-world example:** An online shopping checkout asks the customer
for the quantity of an item. Convert the entered quantity to an integer
before calculating the bill.

------------------------------------------------------------------------

## 4. Operators

Operators perform actions on values.

  -----------------------------------------------------------------------
  Operator group          Examples                Purpose
  ----------------------- ----------------------- -----------------------
  Arithmetic              `+ - * / // % **`       Calculations

  Comparison              `== != > < >= <=`       Compare values

  Assignment              `= += -= *=`            Assign or update values

  Logical                 `and`, `or`, `not`      Combine conditions

  Membership              `in`, `not in`          Check membership

  Identity                `is`, `is not`          Check whether two
                                                  references point to the
                                                  same object
  -----------------------------------------------------------------------

``` python
price = 500
quantity = 3
total = price * quantity

print(total)  # 1500
```

**Real-world example:** A shopping cart uses multiplication to calculate
item totals, addition to calculate the bill, and comparison operators to
check whether a customer qualifies for a discount.

------------------------------------------------------------------------

## 5. Conditions

Conditions allow a program to make decisions.

### `if`

Runs code when a condition is true.

### `if/else`

Chooses between two paths.

### `if/elif/else`

Checks multiple possible conditions.

``` python
marks = 76

if marks >= 80:
    grade = "A"
elif marks >= 70:
    grade = "B"
elif marks >= 60:
    grade = "C"
else:
    grade = "Needs improvement"

print(grade)
```

**Real-world uses:** - A banking app checks whether the account balance
is enough before a withdrawal. - A login page checks whether the entered
password is correct. - A university system assigns grades based on
marks. - An online store checks whether an order qualifies for free
delivery.

------------------------------------------------------------------------

## 6. Loops

Loops repeat code and reduce unnecessary repetition.

### `for` loop

Used when iterating over a sequence or a known collection of items.

``` python
subjects = ["Math", "English", "Computer"]

for subject in subjects:
    print(subject)
```

### `while` loop

Repeats while a condition remains true.

``` python
attempts = 0

while attempts < 3:
    print("Please enter your PIN")
    attempts += 1
```

### `break`

Stops a loop immediately.

### `continue`

Skips the current iteration and moves to the next one.

### `range()`

Generates a sequence of numbers, commonly used with `for`.

``` python
for number in range(1, 6):
    print(number)
```

**Real-world uses:** - A login system repeats a PIN prompt for a limited
number of attempts. - A billing system processes every product in a
cart. - A result system calculates marks for every student. - A
data-cleaning script checks every row in a dataset.

------------------------------------------------------------------------

## 7. Strings and String Methods

A string is text written inside quotes.

``` python
message = "  Learn Python Programming  "
```

Useful string methods:

  Method                 Purpose
  ---------------------- -------------------------------------------
  `.lower()`             Converts text to lowercase
  `.upper()`             Converts text to uppercase
  `.title()`             Capitalizes the first letter of each word
  `.strip()`             Removes spaces from the beginning and end
  `.replace(old, new)`   Replaces part of a string
  `.split()`             Splits a string into a list
  `.join()`              Joins strings together
  `.find()`              Finds the position of text
  `.count()`             Counts occurrences
  `.startswith()`        Checks the beginning of text
  `.endswith()`          Checks the ending of text

``` python
email = "  STUDENT@EXAMPLE.COM "
clean_email = email.strip().lower()
print(clean_email)
```

**Real-world uses:** - Cleaning names and email addresses in
registration forms. - Searching text in documents. - Counting words in
reviews. - Standardizing product names before saving them to a database.

------------------------------------------------------------------------

## 8. String Slicing

Slicing extracts part of a string or sequence.

**Syntax:** `sequence[start:stop:step]`

-   `start`: index where extraction begins.
-   `stop`: index where extraction ends (the stop position is not
    included).
-   `step`: how many positions to move each time.

``` python
word = "PYTHON"

print(word[0:3])   # PYT
print(word[:4])    # PYTH
print(word[2:])    # THON
print(word[::2])   # PTO
print(word[::-1])  # NOHTYP
```

Python indexing starts at `0`. Negative indexes count from the end.

**Real-world uses:** - Showing only the first few characters of a long
username. - Extracting a year or code from a formatted string. -
Reversing text to perform a simple palindrome check. - Displaying a
shortened product description.

------------------------------------------------------------------------

## 9. Lists

A list stores multiple values in an ordered and changeable collection.
Duplicate values are allowed.

``` python
marks = [78, 85, 90]
```

Important operations:

``` python
marks.append(95)       # Add one item at the end
marks.insert(0, 70)    # Add at a specific index
marks.remove(85)       # Remove a matching value
last_item = marks.pop() # Remove and return an item
marks[0] = 80          # Update an item
print(len(marks))      # Number of items
```

**Real-world uses:** - Shopping cart product lists. - A list of student
marks. - Tasks in a to-do application. - Records waiting to be
processed.

------------------------------------------------------------------------

## 10. Tuples

A tuple is an ordered collection that cannot be changed after creation.

``` python
location = (33.6844, 73.0479)
```

Useful operations include indexing, slicing, `len()`, `min()`, and
`max()`.

**Real-world uses:** - Storing a fixed coordinate pair (latitude and
longitude). - Keeping fixed RGB color values. - Returning multiple
values from a function.

Choose a tuple when the collection should remain fixed. Choose a list
when items need to be added, removed, or updated.

------------------------------------------------------------------------

## 11. Sets

A set stores unique values. It does not preserve a dependable positional
order, so do not use indexes to access set items.

``` python
course_ids = {101, 102, 101, 103}
print(course_ids)  # Each value appears only once
```

Important operations:

``` python
set_a = {1, 2, 3}
set_b = {3, 4, 5}

print(set_a.union(set_b))
print(set_a.intersection(set_b))
print(set_a.difference(set_b))
```

**Real-world uses:** - Removing duplicate email addresses. - Finding
students enrolled in both courses. - Comparing permissions or tags. -
Finding unique visitors to a website.

------------------------------------------------------------------------

## 12. Dictionaries

A dictionary stores information as key-value pairs.

``` python
student = {
    "name": "Ali",
    "age": 20,
    "marks": 85
}

print(student["name"])
student["marks"] = 90
student["department"] = "AI"
```

Useful methods:

-   `.keys()` -- gets keys.
-   `.values()` -- gets values.
-   `.items()` -- gets key-value pairs.
-   `.get(key)` -- safely retrieves a value.
-   `.update()` -- adds or updates information.
-   `.pop(key)` -- removes a key and returns its value.

**Real-world uses:** - A user profile stores name, email, and role. - An
inventory system stores product IDs and quantities. - An API commonly
exchanges structured information in JSON-like key-value form. - A
student record stores marks for multiple subjects.

------------------------------------------------------------------------

## 13. Sorting

Sorting arranges data in a particular order.

### `sorted()`

Returns a new sorted list and leaves the original iterable unchanged.

``` python
numbers = [5, 2, 9, 1]
ascending = sorted(numbers)
descending = sorted(numbers, reverse=True)
```

### `.sort()`

Sorts a list in place.

``` python
numbers = [5, 2, 9, 1]
numbers.sort()
numbers.sort(reverse=True)
```

### Sorting with `key`

Use `key` when sorting more complex data.

``` python
students = [
    {"name": "Ali", "marks": 80},
    {"name": "Sara", "marks": 95},
    {"name": "Ahmed", "marks": 70}
]

students_sorted = sorted(
    students,
    key=lambda student: student["marks"],
    reverse=True
)
```

**Real-world uses:** - Ranking students by marks. - Showing products
from lowest to highest price. - Displaying newest orders first. -
Sorting employees by salary or name.

**Important difference:** `.sort()` changes the original list and
returns `None`. `sorted()` returns a new sorted list.

------------------------------------------------------------------------

## 14. Functions

A function is a reusable block of code that performs a particular task.

``` python
def calculate_total(price, quantity):
    total = price * quantity
    return total

bill = calculate_total(500, 3)
print(bill)
```

Important terms:

-   `def`: defines a function.
-   Parameter: variable listed in the function definition.
-   Argument: actual value passed when calling the function.
-   `return`: sends a result back to the caller.
-   A function can accept inputs, perform work, and return output.

### Common function styles

``` python
def greet():
    print("Welcome")

def greet_user(name):
    print("Welcome", name)

def add(a, b):
    return a + b
```

**Real-world uses:** - `calculate_tax()` calculates tax in a billing
application. - `validate_email()` checks user input during
registration. - `send_notification()` sends an alert. -
`calculate_average()` calculates student results.

Functions make code reusable, easier to test, and easier to maintain.

------------------------------------------------------------------------

## 15. Scope: Local and Global Variables

**Local variable:** Created inside a function and normally available
only there.

**Global variable:** Created outside functions and accessible throughout
the module. Use `global` only when a function needs to reassign a global
variable.

``` python
university = "ABC University"

def display_university():
    course = "Artificial Intelligence"  # Local variable
    print(university)
    print(course)

display_university()
```

**Real-world example:** An application may have a shared configuration
value, while a function uses local variables to calculate one customer's
bill.

------------------------------------------------------------------------

## 16. `*args` and `**kwargs`

### `*args`

Accepts any number of positional arguments. Inside the function, `args`
is a tuple.

``` python
def calculate_sum(*args):
    return sum(args)

print(calculate_sum(10, 20, 30))
```

### `**kwargs`

Accepts any number of keyword arguments. Inside the function, `kwargs`
is a dictionary.

``` python
def display_profile(**kwargs):
    for key, value in kwargs.items():
        print(key, ":", value)

display_profile(name="Ali", age=20, course="AI")
```

**Real-world uses:** - `*args`: calculating a bill from a variable
number of item prices. - `**kwargs`: passing optional profile settings
or configuration options to a function.

------------------------------------------------------------------------

## 17. Lambda, map, filter, and Comprehensions

### Lambda

A lambda is a short anonymous function, often used for a small
operation.

``` python
square = lambda number: number ** 2
print(square(5))
```

### `map()`

Applies a function to every item in an iterable.

``` python
numbers = [1, 2, 3]
squares = list(map(lambda number: number ** 2, numbers))
```

### `filter()`

Keeps items that pass a condition.

``` python
numbers = [1, 2, 3, 4, 5, 6]
evens = list(filter(lambda number: number % 2 == 0, numbers))
```

### List comprehension

A concise way to create a list.

``` python
numbers = [1, 2, 3, 4, 5]
squares = [number ** 2 for number in numbers]
evens = [number for number in numbers if number % 2 == 0]
```

Dictionary comprehension:

``` python
squares = {number: number ** 2 for number in range(1, 5)}
```

**Real-world uses:** - Applying a discount to every product price. -
Filtering out students who did not pass. - Converting raw data into a
clean format. - Creating a lookup table from existing records.

Use a normal `def` function when the operation is complex or needs a
descriptive name.

------------------------------------------------------------------------

## 18. Exception Handling

Exception handling prevents a program from stopping unexpectedly when an
error occurs.

``` python
try:
    number = int(input("Enter a number: "))
    result = 100 / number
    print(result)
except ValueError:
    print("Please enter a valid whole number.")
except ZeroDivisionError:
    print("You cannot divide by zero.")
finally:
    print("Program finished.")
```

Keywords:

-   `try`: code that may produce an exception.
-   `except`: handles a matching exception.
-   `else`: runs if no exception occurs in the `try` block.
-   `finally`: runs whether an exception occurs or not.
-   `raise`: raises an exception intentionally.

Common exceptions:

  Exception             Typical cause
  --------------------- --------------------------------------
  `ValueError`          A value has an unsuitable format
  `TypeError`           An operation uses an unsuitable type
  `ZeroDivisionError`   Division by zero
  `FileNotFoundError`   A file does not exist
  `KeyError`            A dictionary key is missing
  `IndexError`          A sequence index is out of range
  `JSONDecodeError`     JSON text is invalid

**Real-world uses:** - Handling incorrect login or form input. - Showing
a useful message if a file is missing. - Preventing a calculator from
crashing on division by zero. - Handling invalid data received from an
API.

------------------------------------------------------------------------

## 19. File Handling

File handling allows a program to store information and read it later.

Common file modes:

  Mode    Purpose
  ------- -----------------------------------------------
  `"r"`   Read a file
  `"w"`   Write; replaces existing content
  `"a"`   Append to the end
  `"x"`   Create a new file; fails if it already exists
  `"b"`   Binary mode modifier
  `"+"`   Read and write modifier

Use `with` so Python closes the file automatically:

``` python
with open("student.txt", "w", encoding="utf-8") as file:
    file.write("Name: Ali\nAge: 20")

with open("student.txt", "r", encoding="utf-8") as file:
    content = file.read()
    print(content)
```

**Real-world uses:** - Saving application logs. - Storing simple student
records. - Reading configuration files. - Exporting reports. - Creating
backups.

For important or multi-user data, a database is generally more suitable
than a plain text file.

------------------------------------------------------------------------

## 20. JSON

JSON (JavaScript Object Notation) is a text format used to store and
exchange structured data. Python's built-in `json` module can convert
between Python data and JSON.

``` python
import json

student = {
    "name": "Ali",
    "age": 20,
    "marks": [80, 90, 85]
}

# Python dictionary to JSON text
json_text = json.dumps(student, indent=4)

# Save JSON text to a file
with open("student.json", "w", encoding="utf-8") as file:
    json.dump(student, file, indent=4)

# Read JSON file into Python data
with open("student.json", "r", encoding="utf-8") as file:
    loaded_student = json.load(file)
```

-   `json.dumps()` converts Python data to a JSON string.
-   `json.loads()` converts a JSON string to Python data.
-   `json.dump()` writes Python data to a JSON file.
-   `json.load()` reads JSON data from a file.

**Real-world uses:** - Web APIs exchange JSON data. - Applications save
settings and preferences. - Small projects store student or product
records. - Tools export structured data for another application.

------------------------------------------------------------------------

## 21. Modules, Imports, and Virtual Environments

### Modules and imports

A module is a Python file that contains reusable code.

Example `calculator.py`:

``` python
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b
```

Use it in another file:

``` python
import calculator

print(calculator.add(10, 5))
```

You can also import selected functions:

``` python
from calculator import add
print(add(10, 5))
```

**Real-world uses:** Dividing a large application into modules such as
`users.py`, `payments.py`, `reports.py`, and `database.py`.

### Virtual environment (`venv`)

A virtual environment keeps a project's installed packages separate from
other Python projects.

Create one:

``` bash
python -m venv .venv
```

Activate on Windows Command Prompt:

``` bat
.venv\Scripts\activate
```

Activate on Windows PowerShell:

``` powershell
.\.venv\Scripts\Activate.ps1
```

Activate on macOS/Linux:

``` bash
source .venv/bin/activate
```

Install a package and save dependencies:

``` bash
python -m pip install requests
python -m pip freeze > requirements.txt
```

Install the saved dependencies later:

``` bash
python -m pip install -r requirements.txt
```

**Real-world use:** A web project and a data analysis project may
require different versions of packages. Separate environments help avoid
dependency conflicts.

------------------------------------------------------------------------

# Object-Oriented Programming (OOP)

## 22. Introduction to OOP

Object-Oriented Programming organizes code around **objects**. An object
combines data (attributes) and behavior (methods).

**Real-world example:** A car has data such as brand, color, and speed.
It also has behaviors such as start, stop, and accelerate.

OOP helps organize larger applications into reusable and understandable
parts.

The four commonly taught pillars of OOP are: 1. Encapsulation 2.
Inheritance 3. Polymorphism 4. Abstraction

------------------------------------------------------------------------

## 23. Classes, Objects, Constructors, and `self`

### Class

A class is a blueprint used to create objects.

### Object

An object is an instance created from a class.

### Constructor: `__init__()`

Python calls `__init__()` when a new object is initialized. It is
commonly used to set the object's initial attributes.

### `self`

`self` refers to the current object. It lets an instance method access
that object's attributes and other methods.

``` python
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_info(self):
        print(self.name, self.age)

student1 = Student("Ali", 20)
student2 = Student("Sara", 21)

student1.display_info()
student2.display_info()
```

**Real-world uses:** - `Student` objects in a university system. -
`Product` objects in an online store. - `Employee` objects in an HR
application. - `Book` objects in a library application.

------------------------------------------------------------------------

## 24. Attributes and Methods

**Attributes** store an object's or class's data.

**Methods** are functions defined inside a class.

### Instance attributes

Belong to a particular object. Different objects can have different
values.

### Class attributes

Shared through the class by its instances unless an instance overrides
the name with its own attribute.

``` python
class Car:
    wheels = 4  # Class attribute

    def __init__(self, brand, color):
        self.brand = brand  # Instance attribute
        self.color = color

car1 = Car("Toyota", "White")
car2 = Car("Honda", "Black")

print(car1.brand)
print(car2.brand)
print(Car.wheels)
```

**Real-world example:** Every car in a simple vehicle model has four
wheels, but each car object can have a different brand and color.

------------------------------------------------------------------------

## 25. Encapsulation and Access Conventions

Encapsulation means keeping related data and methods together and
controlling how an object's data is accessed or changed.

Python uses naming conventions rather than strict access modifiers like
some other languages:

-   `name`: public; intended for normal access.
-   `_name`: protected-style convention; signals that it is intended for
    internal or subclass use.
-   `__name`: name-mangled attribute; makes accidental access from
    outside harder, but is not absolute security.

``` python
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def get_balance(self):
        return self.__balance

account = BankAccount(1000)
account.deposit(500)
print(account.get_balance())
```

**Real-world uses:** - A bank account controls balance changes through
deposit and withdrawal methods. - A shopping application validates
product quantity before updating stock. - A user profile controls
changes to important account information.

Do not treat a double underscore as a security system. Real applications
also need proper authentication, authorization, and secure storage.

------------------------------------------------------------------------

## 26. Inheritance

Inheritance allows a child class to reuse and extend the attributes and
methods of a parent class.

``` python
class Vehicle:
    def __init__(self, brand):
        self.brand = brand

    def start(self):
        print("Vehicle started")

class Car(Vehicle):
    def open_trunk(self):
        print("Trunk opened")

car = Car("Toyota")
car.start()
car.open_trunk()
```

Common inheritance structures:

-   **Single:** one child inherits from one parent.
-   **Multilevel:** a class inherits from a class that already inherits
    from another class.
-   **Hierarchical:** multiple child classes inherit from one parent.
-   **Multiple:** one child class inherits from more than one parent.

**Real-world uses:** - `Person` can be a parent of `Student` and
`Teacher`. - `Vehicle` can be a parent of `Car`, `Bike`, and `Truck`. -
`Employee` can be a parent of `Manager` and `Developer`.

Use inheritance when the child really is a specialized type of the
parent. Do not use it only to avoid writing a few lines of code.

------------------------------------------------------------------------

## 27. Polymorphism and Method Overriding

Polymorphism means a common interface can work with objects that behave
differently.

### Method overriding

A child class provides its own implementation of a method inherited from
its parent.

``` python
class Payment:
    def process_payment(self):
        print("Processing a general payment")

class CardPayment(Payment):
    def process_payment(self):
        print("Processing card payment")

class WalletPayment(Payment):
    def process_payment(self):
        print("Processing wallet payment")

payments = [CardPayment(), WalletPayment()]

for payment in payments:
    payment.process_payment()
```

**Real-world uses:** - A checkout system processes card, bank transfer,
and mobile wallet payments. - Different report types implement their own
`generate()` method. - Different notification services implement
`send()` in their own way.

The caller can use the same method name without needing to know every
implementation detail.

------------------------------------------------------------------------

## 28. Abstraction

Abstraction exposes what an object can do while hiding the details of
how it does it.

Python supports abstract base classes through the `abc` module.

``` python
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

rectangle = Rectangle(5, 4)
print(rectangle.area())
```

A class with unimplemented abstract methods cannot normally be
instantiated until a concrete subclass implements those methods.

**Real-world uses:** - A payment interface requires every payment type
to provide a `pay()` method. - A storage interface defines `save()` and
`load()` while different storage systems implement them. - A
notification interface defines `send()` for email, SMS, and push
notifications.

------------------------------------------------------------------------

## 29. Instance, Class, and Static Methods

### Instance method

-   Uses `self`.
-   Works with an individual object's data.

### Class method

-   Uses `@classmethod` and receives `cls`.
-   Works with class-level data or provides an alternative class
    constructor.

### Static method

-   Uses `@staticmethod`.
-   Does not automatically receive `self` or `cls`.
-   Useful for a related utility operation that does not need object or
    class state.

``` python
class Student:
    university = "ABC University"

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    # Instance method
    def display(self):
        print(self.name, self.marks)

    # Class method
    @classmethod
    def change_university(cls, new_name):
        cls.university = new_name

    # Static method
    @staticmethod
    def valid_marks(marks):
        return 0 <= marks <= 100

student = Student("Ali", 85)
student.display()

Student.change_university("XYZ University")
print(Student.university)
print(Student.valid_marks(85))
```

**Real-world uses:** - Instance method: display one employee's
details. - Class method: update a company-wide setting. - Static method:
validate whether a price or marks value is valid.

------------------------------------------------------------------------

## 30. `super()`

`super()` gives access to methods from the next class in the method
resolution order (MRO). It is commonly used in a child class to reuse
parent-class behavior.

``` python
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class Student(Person):
    def __init__(self, name, age, roll_number):
        super().__init__(name, age)
        self.roll_number = roll_number

student = Student("Ali", 20, "AI-101")
print(student.name)
print(student.age)
print(student.roll_number)
```

**Real-world use:** A `Student` class reuses common person information
such as name and age, then adds student-specific information such as a
roll number.

------------------------------------------------------------------------

## 31. Putting OOP Concepts Together

A small example combining inheritance, encapsulation, overriding, and
polymorphism:

``` python
class Employee:
    def __init__(self, name):
        self.name = name

    def calculate_salary(self):
        raise NotImplementedError("Child classes must implement this method")

class FullTimeEmployee(Employee):
    def __init__(self, name, monthly_salary):
        super().__init__(name)
        self.__monthly_salary = monthly_salary

    def calculate_salary(self):
        return self.__monthly_salary

class PartTimeEmployee(Employee):
    def __init__(self, name, hourly_rate, hours):
        super().__init__(name)
        self.hourly_rate = hourly_rate
        self.hours = hours

    def calculate_salary(self):
        return self.hourly_rate * self.hours

employees = [
    FullTimeEmployee("Ali", 80000),
    PartTimeEmployee("Sara", 1000, 40)
]

for employee in employees:
    print(employee.name, employee.calculate_salary())
```

This example demonstrates: - **Inheritance:** both employee types
inherit from `Employee`. - **Encapsulation:** the full-time salary is
stored in a double-underscore attribute. - **Method overriding:** each
child provides its own `calculate_salary()`. - **Polymorphism:** the
loop calls the same method on different employee objects. -
**`super()`:** child constructors reuse the parent constructor.

For a larger application, consider using an abstract base class for
`Employee` so every concrete employee type must implement
`calculate_salary()`.

------------------------------------------------------------------------

## 32. Suggested Practice Projects

Build these projects gradually. Start with basic Python, then improve
them using functions, files, and OOP.

  -----------------------------------------------------------------------
  Project                 Concepts to practice    Real-world purpose
  ----------------------- ----------------------- -----------------------
  Calculator              Input, operators,       Basic calculation tool
                          conditions, functions,  
                          exceptions              

  Number Guessing Game    Conditions, loops,      Simple interactive game
                          random module           

  Student Marks System    Lists, dictionaries,    Student result
                          loops, sorting,         management
                          functions               

  Contact Book            Dictionaries,           Store and manage
                          functions, JSON, file   contacts
                          handling                

  Employee Management     Functions,              Manage employee records
                          dictionaries, CRUD      
                          operations, JSON        

  ATM System              Classes, objects,       Simulate banking
                          encapsulation,          operations
                          exceptions              

  Library Management      OOP, inheritance, JSON, Manage books and
                          searching and sorting   borrowing

  Online Shopping Cart    Classes, lists,         Manage products and
                          methods, conditions     order totals
  -----------------------------------------------------------------------

CRUD means **Create, Read, Update, and Delete**.

------------------------------------------------------------------------

## 33. Daily Practice Checklist

Use this checklist while studying and revising:

-   [ ] Variables, data types, input/output, and type casting
-   [ ] Arithmetic, comparison, logical, and membership operators
-   [ ] `if`, `elif`, and `else`
-   [ ] `for`, `while`, `break`, and `continue`
-   [ ] String methods and slicing
-   [ ] Lists, tuples, sets, and dictionaries
-   [ ] Sorting with `sort()`, `sorted()`, and `key`
-   [ ] Functions, parameters, arguments, and `return`
-   [ ] Local and global scope
-   [ ] `*args`, `**kwargs`, lambda, `map()`, and `filter()`
-   [ ] List and dictionary comprehensions
-   [ ] Exception handling
-   [ ] File handling and JSON
-   [ ] Modules, imports, `venv`, and `requirements.txt`
-   [ ] Classes, objects, constructors, `self`, attributes, and methods
-   [ ] Encapsulation, inheritance, polymorphism, and abstraction
-   [ ] Instance, class, and static methods
-   [ ] Method overriding and `super()`
-   [ ] Complete at least one mini project without copying a solution

## How to Use This README

1.  Read one topic at a time.
2.  Run the examples yourself.
3.  Change the values and observe the output.
4.  Write a small program based on the real-world use case.
5.  Solve practice questions without copying solutions.
6.  Commit your work to GitHub regularly.

**Learning goal:** Understand not only Python syntax, but also why and
where each concept is used when building real applications.

------------------------------------------------------------------------

# 34. Real-World, Production-Level, and Company-Level Python Examples

This section connects the Python topics above to systems that companies
actually build and maintain. The examples are simplified learning models
of common engineering patterns. A real production system also needs
tests, logging, security, monitoring, code reviews, deployment
processes, and database or service integration.

## 34.1 Variables and Data Types --- E-commerce Order Service

**Company scenario:** An online shopping company receives an order. The
application needs to store the customer ID, order total, payment status,
and whether the order is paid.

``` python
customer_id = 1052
order_total = 2499.99
payment_status = "pending"
is_paid = False
```

**Where it is used:** Order services, payment systems, inventory
systems, customer profiles, and reporting tools.

**Production note:** Use clear variable names, validate incoming values,
and use `decimal.Decimal` rather than `float` for financial calculations
where exact decimal arithmetic matters.

## 34.2 Input, Output, and Type Casting --- Customer Registration API

**Company scenario:** A registration endpoint receives a customer's age
as text from a web form. The backend validates and converts it before
using it.

``` python
def parse_age(raw_age: str) -> int:
    age = int(raw_age)

    if not 0 <= age <= 120:
        raise ValueError("Age is outside the accepted range")

    return age
```

**Where it is used:** Registration forms, checkout forms, admin
dashboards, and API request validation.

**Production note:** In web applications, use a validation library or
framework schema for request validation. Do not trust browser-side
validation alone.

## 34.3 Operators --- Billing and Discount Calculation

**Company scenario:** A retail platform calculates a cart subtotal and
applies a discount.

``` python
prices = [1200, 800, 500]
subtotal = sum(prices)
discount_rate = 0.10
discount_amount = subtotal * discount_rate
final_total = subtotal - discount_amount
```

**Where it is used:** Shopping carts, invoices, subscriptions, payroll
calculations, and sales reports.

**Production note:** Define rules for rounding, tax, currency, refunds,
and discounts. Use decimal arithmetic for money and keep calculation
rules in one tested service rather than duplicating them across screens.

## 34.4 Conditions --- Fraud and Eligibility Rules

**Company scenario:** A payment platform may flag an unusually large
transaction for additional review.

``` python
def transaction_review_required(amount: float, verified: bool) -> bool:
    if amount < 0:
        raise ValueError("Amount cannot be negative")

    if amount >= 100_000 and not verified:
        return True

    return False
```

**Where it is used:** Payment review, account permissions, loan
eligibility workflows, delivery fees, and subscription access.

**Production note:** This is only a basic rule example, not a real fraud
detector. Real fraud systems combine multiple signals, risk models,
audit trails, and human review.

## 34.5 Loops --- Processing Orders in a Batch

**Company scenario:** An e-commerce company processes a batch of orders
and calculates the total revenue from successfully paid orders.

``` python
orders = [
    {"order_id": 1, "amount": 1200, "status": "paid"},
    {"order_id": 2, "amount": 800, "status": "pending"},
    {"order_id": 3, "amount": 500, "status": "paid"},
]

revenue = 0

for order in orders:
    if order["status"] == "paid":
        revenue += order["amount"]

print("Paid revenue:", revenue)
```

**Where it is used:** Batch jobs, payroll processing, report generation,
inventory updates, data imports, and notification queues.

**Production note:** Large companies do not normally load unlimited
records into memory and process them in one loop. They use pagination,
database queries, streaming, task queues, retries, and monitoring.

## 34.6 Strings and String Methods --- Log and Customer Data Cleaning

**Company scenario:** A support platform normalizes email addresses
before searching for a customer.

``` python
def normalize_email(email: str) -> str:
    return email.strip().lower()

email = normalize_email("  CUSTOMER@EXAMPLE.COM ")
```

**Where it is used:** Search, registration, log analysis, CSV imports,
customer support, and data pipelines.

**Production note:** Normalization rules depend on the data type. Do not
blindly change all text to lowercase; some identifiers and passwords are
case-sensitive.

## 34.7 String Slicing --- Masking Sensitive Identifiers

**Company scenario:** An internal dashboard shows only the last four
characters of an account reference.

``` python
def mask_reference(reference: str) -> str:
    if len(reference) <= 4:
        return "*" * len(reference)

    return "*" * (len(reference) - 4) + reference[-4:]

print(mask_reference("ACCT-839274"))
```

**Where it is used:** Masked account references, support dashboards,
order tracking, and display formatting.

**Production note:** Masking is not encryption or access control. Do not
log full payment-card numbers, passwords, access tokens, or other
secrets.

## 34.8 Lists --- Shopping Cart and Task Queues

**Company scenario:** A shopping cart service stores the items selected
by a customer.

``` python
cart_items = [
    {"sku": "KB-01", "quantity": 1},
    {"sku": "MS-02", "quantity": 2},
]

for item in cart_items:
    print(item["sku"], item["quantity"])
```

**Where it is used:** Shopping carts, pending tasks, product
recommendations, and temporary in-memory collections.

**Production note:** A real cart usually needs persistent storage, stock
checks, price verification, concurrency handling, and expiration rules.
Do not assume the browser's submitted price is trustworthy.

## 34.9 Tuples --- Coordinates and Fixed Return Values

**Company scenario:** A delivery application represents a location as a
latitude and longitude pair.

``` python
warehouse_location = (33.6844, 73.0479)
latitude, longitude = warehouse_location
```

**Where it is used:** Geographic coordinates, fixed configuration pairs,
and functions that return multiple values.

**Production note:** Use a named structure or a typed model when values
need clear field names, validation, or additional attributes.

## 34.10 Sets --- Removing Duplicate Events

**Company scenario:** An analytics job receives repeated event IDs and
needs to identify unique IDs in a batch.

``` python
event_ids = [101, 102, 101, 103, 102]
unique_event_ids = set(event_ids)

print(unique_event_ids)
```

**Where it is used:** Deduplication, tag matching, permission
comparisons, and finding common customers or products.

**Production note:** Sets are useful for in-memory uniqueness checks,
but they do not replace database unique constraints. If order matters,
preserve it separately.

## 34.11 Dictionaries --- API Payloads and Product Records

**Company scenario:** A product service represents one product as
key-value data.

``` python
product = {
    "sku": "LAP-204",
    "name": "Business Laptop",
    "price": 125000,
    "in_stock": True,
}

print(product.get("name"))
```

**Where it is used:** API payloads, configuration, cached records, event
messages, and JSON data.

**Production note:** Validate required keys and value types at system
boundaries. For larger applications, typed models or schema validation
make data contracts easier to maintain.

## 34.12 Sorting --- Marketplace Search Results

**Company scenario:** A marketplace displays products from the lowest
price to the highest price.

``` python
products = [
    {"name": "Keyboard", "price": 2500},
    {"name": "Mouse", "price": 1200},
    {"name": "Monitor", "price": 42000},
]

products_by_price = sorted(
    products,
    key=lambda product: product["price"]
)
```

**Where it is used:** Product catalogs, leaderboards, employee reports,
search results, and analytics.

**Production note:** For millions of records, sorting should usually
happen in a database or search engine with indexes and pagination rather
than loading everything into Python.

## 34.13 Functions --- Reusable Pricing Service

**Company scenario:** Multiple parts of a shopping application need to
calculate an order subtotal. A shared function prevents inconsistent
calculations.

``` python
from decimal import Decimal

def calculate_subtotal(items: list[dict]) -> Decimal:
    total = Decimal("0")

    for item in items:
        price = Decimal(str(item["unit_price"]))
        quantity = int(item["quantity"])

        if price < 0 or quantity < 0:
            raise ValueError("Price and quantity must be non-negative")

        total += price * quantity

    return total
```

**Where it is used:** Pricing, tax calculations, validation, report
generation, and reusable business rules.

**Production note:** Keep functions focused, give them clear inputs and
outputs, document important rules, and write automated tests for edge
cases.

## 34.14 Scope --- Application Configuration

**Company scenario:** A service reads configuration once and passes the
required settings into functions or service objects.

``` python
def create_greeting(name: str, company_name: str) -> str:
    return f"Welcome to {company_name}, {name}!"

message = create_greeting("Sara", "Example Technologies")
```

**Where it is used:** Application settings, service configuration,
request handling, and test setup.

**Production note:** Avoid changing global variables from many parts of
an application. Explicitly passing dependencies makes code easier to
test and safer to maintain.

## 34.15 `*args` and `**kwargs` --- Flexible Utility and Configuration Functions

**Company scenario:** A reporting utility accepts a variable number of
values, while a notification function accepts optional settings.

``` python
def calculate_total(*amounts):
    return sum(amounts)

def build_notification(message, **options):
    channel = options.get("channel", "email")
    priority = options.get("priority", "normal")

    return {
        "message": message,
        "channel": channel,
        "priority": priority,
    }
```

**Where it is used:** Utility libraries, wrappers, configuration
helpers, logging adapters, and framework APIs.

**Production note:** Flexible arguments are useful, but public company
APIs should document accepted options and reject unsupported values when
appropriate.

## 34.16 Lambda, `map()`, `filter()`, and Comprehensions --- Data Pipelines

**Company scenario:** A data team filters active customers and
transforms their purchase totals for a report.

``` python
customers = [
    {"name": "Ali", "active": True, "total": 5000},
    {"name": "Sara", "active": False, "total": 3000},
    {"name": "Ahmed", "active": True, "total": 7000},
]

active_customers = [
    customer for customer in customers
    if customer["active"]
]

totals_with_tax = list(
    map(lambda customer: customer["total"] * 1.05, active_customers)
)
```

**Where it is used:** ETL pipelines, reporting, data cleaning,
analytics, and transformation of API results.

**Production note:** For large datasets, use database-side filtering or
tools such as Pandas, Polars, or distributed data-processing systems.
Keep complex transformations readable rather than forcing everything
into lambdas.

## 34.17 Exception Handling --- Reliable Payment Workflow

**Company scenario:** A payment service validates an amount and handles
expected input errors without exposing internal details to the customer.

``` python
def validate_payment_amount(raw_amount: str) -> float:
    try:
        amount = float(raw_amount)
    except ValueError as error:
        raise ValueError("Enter a valid payment amount") from error

    if amount <= 0:
        raise ValueError("Payment amount must be greater than zero")

    return amount
```

**Where it is used:** Payment processing, file imports, API calls,
database access, and background jobs.

**Production note:** Catch specific exceptions, log technical details
securely, return safe messages to users, and define retry rules only for
errors that may recover. Never silently ignore payment failures.

## 34.18 File Handling --- Application Logs and Report Exports

**Company scenario:** A scheduled report job exports a small CSV file
for an operations team.

``` python
import csv

rows = [
    {"order_id": 1001, "status": "paid"},
    {"order_id": 1002, "status": "pending"},
]

with open("orders_report.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["order_id", "status"])
    writer.writeheader()
    writer.writerows(rows)
```

**Where it is used:** Report exports, import jobs, log files, backups,
and data exchange.

**Production note:** Use managed log rotation and centralized logging
for application logs. Protect exported files, control access, validate
imported content, and avoid storing secrets in plain text.

## 34.19 JSON --- Communication Between Company Services

**Company scenario:** An order service sends structured order
information to another service.

``` python
import json

event = {
    "event_type": "order_created",
    "order_id": 5012,
    "customer_id": 1052,
    "status": "pending",
}

message = json.dumps(event)
received_event = json.loads(message)
```

**Where it is used:** REST APIs, event queues, application
configuration, and service-to-service communication.

**Production note:** Define and version message schemas, validate
incoming JSON, handle missing or unknown fields, and never assume every
message is valid.

## 34.20 Modules and Imports --- Company Codebase Structure

**Company scenario:** A growing application separates responsibilities
into modules instead of keeping all code in one file.

``` text
company_app/
    app.py
    services/
        order_service.py
        payment_service.py
    repositories/
        order_repository.py
    validators/
        payment_validator.py
```

Example import:

``` python
from services.order_service import create_order
from validators.payment_validator import validate_payment
```

**Where it is used:** Backend applications, automation tools, data
platforms, and internal company software.

**Production note:** Organize modules around clear responsibilities.
Avoid circular imports and keep business logic separate from HTTP
routes, database access, and presentation code.

## 34.21 Virtual Environments --- Reproducible Team Development

**Company scenario:** Every developer on a team needs compatible project
dependencies.

``` bash
python -m venv .venv
python -m pip install -r requirements.txt
```

A team can document dependencies in `requirements.txt` and use a
consistent Python version.

**Where it is used:** Team development, CI pipelines, staging
environments, and deployment preparation.

**Production note:** Do not commit the `.venv` directory. Use dependency
pinning or a lock file, review dependency security, and keep development
and production dependencies appropriately separated.

------------------------------------------------------------------------

# 35. Company-Level OOP Examples

## 35.1 Classes and Objects --- Employee Management Platform

**Company scenario:** An HR platform manages thousands of employees.
Each employee has individual information and actions.

``` python
class Employee:
    def __init__(self, employee_id, name, department):
        self.employee_id = employee_id
        self.name = name
        self.department = department

    def display_profile(self):
        return {
            "employee_id": self.employee_id,
            "name": self.name,
            "department": self.department,
        }

employee_1 = Employee(1001, "Ali", "Engineering")
employee_2 = Employee(1002, "Sara", "Human Resources")
```

**Where it is used:** HR platforms, CRM systems, inventory software,
banking applications, and order management systems.

**Production note:** Objects represent application data and behavior.
Persistent employee records belong in a database, not only in Python
objects in memory.

## 35.2 Constructors and `self` --- Creating Valid Business Objects

**Company scenario:** A company wants every new product object to start
with a valid SKU and price.

``` python
class Product:
    def __init__(self, sku, name, price):
        if price < 0:
            raise ValueError("Price cannot be negative")

        self.sku = sku
        self.name = name
        self.price = price
```

**Where it is used:** Creating customers, products, invoices,
subscriptions, and transactions.

**Production note:** Put essential object invariants in a clear
validation layer. For complex models, use dedicated validation libraries
or domain model patterns.

## 35.3 Instance and Class Attributes --- Multi-Branch Company

**Company scenario:** A company has many branch objects, but they share
a common company name.

``` python
class Branch:
    company_name = "Example Technologies"

    def __init__(self, city):
        self.city = city

branch_1 = Branch("Islamabad")
branch_2 = Branch("Lahore")
```

**Where it is used:** Shared model defaults, application-wide constants,
and common class behavior.

**Production note:** Do not store changing, user-specific, or
security-sensitive application state in class attributes. Shared mutable
class attributes can accidentally affect multiple objects.

## 35.4 Encapsulation --- Bank Account Domain Model

**Company scenario:** A banking application should not allow arbitrary
balance changes. Operations must follow business rules.

``` python
class BankAccount:
    def __init__(self, opening_balance=0):
        if opening_balance < 0:
            raise ValueError("Opening balance cannot be negative")

        self.__balance = opening_balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive")

        self.__balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive")

        if amount > self.__balance:
            raise ValueError("Insufficient funds")

        self.__balance -= amount

    def get_balance(self):
        return self.__balance
```

**Where it is used:** Banking domain models, inventory quantity rules,
account settings, and subscription state.

**Production note:** Python name-mangling is not a security boundary.
Real financial systems also require authorization, database
transactions, audit logs, concurrency controls, and secure
infrastructure.

## 35.5 Inheritance --- Employee Roles in an HR System

**Company scenario:** Full-time and part-time employees share common
information but have different salary rules.

``` python
class Employee:
    def __init__(self, name, employee_id):
        self.name = name
        self.employee_id = employee_id

class FullTimeEmployee(Employee):
    def __init__(self, name, employee_id, monthly_salary):
        super().__init__(name, employee_id)
        self.monthly_salary = monthly_salary

class PartTimeEmployee(Employee):
    def __init__(self, name, employee_id, hourly_rate):
        super().__init__(name, employee_id)
        self.hourly_rate = hourly_rate
```

**Where it is used:** HR systems, document types, notification types,
and product categories.

**Production note:** Prefer composition when a system needs to combine
independent capabilities. Deep inheritance hierarchies can become
difficult to change.

## 35.6 Polymorphism and Method Overriding --- Payment Providers

**Company scenario:** A checkout service supports different payment
providers through a shared method.

``` python
class PaymentProvider:
    def pay(self, amount):
        raise NotImplementedError

class CardProvider(PaymentProvider):
    def pay(self, amount):
        return f"Card payment requested for {amount}"

class WalletProvider(PaymentProvider):
    def pay(self, amount):
        return f"Wallet payment requested for {amount}"

def checkout(provider, amount):
    return provider.pay(amount)
```

**Where it is used:** Payment gateways, notification providers, shipping
services, file exporters, and cloud storage adapters.

**Production note:** This example only demonstrates the interface
pattern. Real payment processing must use the provider's official
SDK/API, authentication, idempotency keys, verified callbacks, secure
secrets, and reconciliation.

## 35.7 Abstraction --- Storage Service Interface

**Company scenario:** An application needs to save documents. The rest
of the application should not depend on whether storage is local or
cloud-based.

``` python
from abc import ABC, abstractmethod

class StorageService(ABC):
    @abstractmethod
    def save(self, filename, content):
        pass

class LocalStorage(StorageService):
    def save(self, filename, content):
        with open(filename, "w", encoding="utf-8") as file:
            file.write(content)
        return filename
```

**Where it is used:** Cloud storage integrations, database adapters,
payment providers, and notification services.

**Production note:** Define clear contracts, error behavior, and return
types. Add another implementation only when the application needs it.

## 35.8 Instance, Class, and Static Methods --- Product Catalog

**Company scenario:** A product catalog has object-specific prices, a
shared company discount, and a reusable price validator.

``` python
class Product:
    discount_rate = 0.10

    def __init__(self, name, price):
        if not self.is_valid_price(price):
            raise ValueError("Invalid price")

        self.name = name
        self.price = price

    def final_price(self):
        return self.price * (1 - self.discount_rate)

    @classmethod
    def set_discount(cls, rate):
        if not 0 <= rate <= 1:
            raise ValueError("Discount must be between 0 and 1")
        cls.discount_rate = rate

    @staticmethod
    def is_valid_price(price):
        return isinstance(price, (int, float)) and price >= 0
```

**Where it is used:** Product catalogs, company-wide configuration,
validation utilities, and model factories.

**Production note:** A company-wide discount may need to come from a
database or configuration service rather than a class attribute when it
changes by store, customer, or campaign.

## 35.9 `super()` --- Reusing Parent Behavior in Business Models

**Company scenario:** A manager is an employee with extra department
information.

``` python
class Employee:
    def __init__(self, name, employee_id):
        self.name = name
        self.employee_id = employee_id

class Manager(Employee):
    def __init__(self, name, employee_id, department):
        super().__init__(name, employee_id)
        self.department = department
```

**Where it is used:** Extending shared constructors and methods in HR,
user-role, and business workflow models.

**Production note:** In multiple inheritance, `super()` follows Python's
method resolution order. Design cooperative classes carefully and
understand the MRO.

------------------------------------------------------------------------

# 36. End-to-End Company Project: Order Management System

This small example connects functions, conditions, loops, dictionaries,
exceptions, classes, encapsulation, and JSON. It demonstrates the shape
of a business application, not a complete production-ready commerce
platform.

``` python
import json
from pathlib import Path

class Order:
    def __init__(self, order_id, customer_name, items):
        if not items:
            raise ValueError("An order must contain at least one item")

        self.order_id = order_id
        self.customer_name = customer_name
        self.items = items
        self.__status = "created"

    def calculate_total(self):
        total = 0

        for item in self.items:
            quantity = item["quantity"]
            price = item["price"]

            if quantity <= 0 or price < 0:
                raise ValueError("Invalid item quantity or price")

            total += quantity * price

        return total

    def mark_as_paid(self):
        if self.__status != "created":
            raise ValueError("Only a new order can be marked as paid")

        self.__status = "paid"

    def to_dict(self):
        return {
            "order_id": self.order_id,
            "customer_name": self.customer_name,
            "items": self.items,
            "total": self.calculate_total(),
            "status": self.__status,
        }


def save_order(order, file_path="orders.json"):
    path = Path(file_path)

    if path.exists():
        try:
            orders = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as error:
            raise ValueError("The order file contains invalid JSON") from error
    else:
        orders = []

    orders.append(order.to_dict())
    path.write_text(
        json.dumps(orders, indent=4),
        encoding="utf-8"
    )


order = Order(
    5001,
    "Ali",
    [
        {"name": "Keyboard", "price": 2500, "quantity": 1},
        {"name": "Mouse", "price": 1200, "quantity": 2},
    ],
)

print("Order total:", order.calculate_total())
order.mark_as_paid()
save_order(order)
```

### Concepts used in this project

  Python concept     How the project uses it
  ------------------ ----------------------------------------
  Variables          Stores order and customer information
  Conditions         Validates order status and item values
  Loops              Calculates the total of all items
  Dictionaries       Represents each item
  Functions          Saves reusable order logic
  Exceptions         Handles invalid order data and JSON
  File handling      Saves order records
  JSON               Stores structured order data
  Class and object   Represents an order
  Constructor        Initializes an order
  Encapsulation      Controls changes to order status
  Methods            Calculates totals and updates status

### What a real company would add

A production order management system would normally require:

1.  **Database:** PostgreSQL or another suitable database instead of a
    shared JSON file.
2.  **API:** FastAPI or Django REST Framework to receive requests.
3.  **Validation:** Request schemas and business-rule validation.
4.  **Authentication:** Verify the identity of the customer or employee.
5.  **Authorization:** Check whether the user is allowed to view or
    update an order.
6.  **Transactions:** Ensure related database changes succeed or fail
    safely together.
7.  **Concurrency control:** Prevent two requests from incorrectly
    updating the same stock or order.
8.  **Payment integration:** Use a verified payment provider
    integration.
9.  **Testing:** Unit tests, integration tests, and end-to-end tests.
10. **Logging and monitoring:** Track failures and application health
    without exposing secrets.
11. **Deployment:** Use environment-based configuration, secure secrets,
    CI/CD, and monitored hosting.
12. **Security:** Validate all external input and apply least-privilege
    access.

------------------------------------------------------------------------

# 37. What Production-Level Python Development Looks Like

Learning syntax is the first step. Company-level development also
requires engineering practices.

  Engineering practice       Why companies use it
  -------------------------- ---------------------------------------------------
  Readable code and naming   Makes code easier for teams to understand
  Functions and modules      Separates responsibilities
  Type hints                 Communicates expected input and output types
  Input validation           Prevents invalid data from entering the system
  Exception handling         Handles failures safely
  Logging                    Helps investigate production issues
  Unit testing               Checks individual functions and classes
  Integration testing        Checks that services work together
  Git and code reviews       Tracks changes and improves quality
  Environment variables      Keeps configuration separate from code
  Database transactions      Protects related data updates
  API documentation          Helps frontend and backend teams integrate
  CI/CD                      Automates checks and deployments
  Monitoring                 Helps teams detect outages and performance issues
  Security practices         Protects users, systems, and company data

## Suggested Tools to Learn Alongside Python

These are examples of commonly used tools and technologies, not
requirements for every Python company.

  -----------------------------------------------------------------------
  Area                    Tools / technologies    Purpose
  ----------------------- ----------------------- -----------------------
  Backend development     Django, FastAPI, Flask  Build web applications
                                                  and APIs

  Databases               PostgreSQL, MySQL,      Store application data
                          SQLite                  

  Data analysis           NumPy, Pandas, Polars   Process and analyze
                                                  data

  Testing                 pytest, unittest        Test code

  API testing             Postman                 Send and inspect API
                                                  requests

  Version control         Git, GitHub             Collaborate and track
                                                  code

  Containers              Docker                  Package applications
                                                  consistently

  Deployment              AWS, Azure, Google      Host applications and
                          Cloud, Vercel (for      services
                          supported workloads)    

  Task processing         Celery, Redis           Run background work

  Code quality            Ruff, Black, mypy       Improve consistency and
                                                  catch issues
  -----------------------------------------------------------------------

## Final Learning Advice

For every Python topic, follow this sequence:

1.  **Understand:** Learn what the concept means.
2.  **Practice:** Write a small program yourself.
3.  **Apply:** Use it in a realistic business scenario.
4.  **Improve:** Add validation, error handling, and tests.
5.  **Integrate:** Combine it with other concepts in a mini project.
6.  **Explain:** Be able to explain why the concept is useful and what
    problem it solves.

**Important:** Production-level development is not simply writing longer
code. It means writing code that is correct, secure, maintainable,
testable, observable, and reliable when many users and systems depend on
it.


---

# 38. Industry Case Studies: Applying Day 1–Day 7 Concepts

This section connects the concepts in the seven-day learning plan to realistic
software used by e-commerce companies, banks, universities, logistics teams,
SaaS platforms, and data teams.

**Important:** These examples are educational, production-inspired examples.
Real production systems also need authentication, authorization, database
transactions, secure secret management, automated tests, monitoring, and
deployment controls. Do not use the simplified examples as-is for handling
real payments, passwords, or customer financial data.

## 38.1 Day 1 — Python Basics in a Retail Order Validation Service

**Industry scenario:** An online store receives orders from its website or
mobile application. Before accepting an order, its backend checks quantities,
prices, delivery charges, and whether the customer is eligible for a discount.

Concepts used:

- Variables and data types to represent order information.
- Input validation and type casting to validate incoming values.
- Operators to calculate totals and discounts.
- Conditions to apply business rules.
- Loops to validate multiple products.
- Exceptions to reject invalid input safely.

```python
def calculate_order_total(items, discount_rate=0.10):
    subtotal = 0.0

    for item in items:
        quantity = item["quantity"]
        price = item["price"]

        if not isinstance(quantity, int) or quantity <= 0:
            raise ValueError("Quantity must be a positive integer.")

        if not isinstance(price, (int, float)) or price < 0:
            raise ValueError("Price must be a valid non-negative number.")

        subtotal += quantity * price

    if subtotal >= 5000:
        discount = subtotal * discount_rate
    else:
        discount = 0

    delivery_fee = 0 if subtotal >= 3000 else 200
    total = subtotal - discount + delivery_fee

    return {
        "subtotal": round(subtotal, 2),
        "discount": round(discount, 2),
        "delivery_fee": delivery_fee,
        "total": round(total, 2)
    }


cart = [
    {"name": "Keyboard", "price": 2500, "quantity": 1},
    {"name": "Mouse", "price": 1200, "quantity": 2}
]

try:
    order_summary = calculate_order_total(cart)
    print(order_summary)
except (TypeError, KeyError, ValueError) as error:
    print("Order could not be processed:", error)
```

**How a company uses this:** The backend calls the order calculation
service before creating an order. The frontend may display an estimated
total, but the backend must calculate and validate the final amount itself.
A real system should use `Decimal` rather than binary floating-point values
for money, and should load prices from a trusted product database instead
of trusting prices sent by a customer.

## 38.2 Day 2 — Functions and Data Structures in an Employee Payroll System

**Industry scenario:** A company's HR system stores employee records,
calculates salary summaries, and produces reports for the payroll team.

Concepts used:

- Dictionaries to represent employee records.
- Lists to store multiple employees.
- Sets to find unique departments.
- Functions to separate payroll responsibilities.
- `*args` to accept multiple salary amounts.
- `**kwargs` to accept optional employee details.
- Lambda and sorting to rank employees.
- Comprehensions and `filter()` to select records.

```python
employees = [
    {
        "employee_id": 101,
        "name": "Ayesha",
        "department": "Engineering",
        "monthly_salary": 120000
    },
    {
        "employee_id": 102,
        "name": "Hamza",
        "department": "Sales",
        "monthly_salary": 90000
    },
    {
        "employee_id": 103,
        "name": "Sara",
        "department": "Engineering",
        "monthly_salary": 135000
    }
]


def calculate_total_salary(*salaries):
    return sum(salaries)


def create_employee(employee_id, name, **details):
    employee = {
        "employee_id": employee_id,
        "name": name
    }
    employee.update(details)
    return employee


def get_department_names(records):
    return {employee["department"] for employee in records}


def get_high_salary_employees(records, minimum_salary):
    return [
        employee
        for employee in records
        if employee["monthly_salary"] >= minimum_salary
    ]


def rank_employees(records):
    return sorted(
        records,
        key=lambda employee: employee["monthly_salary"],
        reverse=True
    )


total_payroll = calculate_total_salary(
    *(employee["monthly_salary"] for employee in employees)
)

departments = get_department_names(employees)
high_salary_employees = get_high_salary_employees(employees, 100000)
ranked_employees = rank_employees(employees)

print("Monthly payroll:", total_payroll)
print("Departments:", departments)
print("High salary employees:", high_salary_employees)
print("Salary ranking:", ranked_employees)
```

**How a company uses this:** HR software uses similar data structures to
prepare payroll previews, filter employees, and generate reports. A real
payroll system also needs role-based access, audit trails, tax rules,
currency handling, and a secure database. Salary data must not be exposed
to employees who are not authorized to view it.

## 38.3 Day 3 — Strings, Files, JSON, Exceptions, Modules, and `venv` in a Data Import Service

**Industry scenario:** A company receives a JSON file containing customer
records from another business system. The import process cleans the data,
checks required fields, rejects invalid records, and stores a report.

Concepts used:

- String methods to normalize names and email addresses.
- Slicing or masking to display only part of an identifier.
- JSON to exchange structured data.
- File handling to read incoming files and write reports.
- Exceptions to handle missing or malformed files.
- Modules to keep validation and import logic separate.
- Virtual environments to keep dependencies isolated.

```python
import json
from pathlib import Path


def clean_customer(record):
    name = record.get("name", "").strip()
    email = record.get("email", "").strip().lower()

    if not name:
        raise ValueError("Customer name is required.")

    if "@" not in email:
        raise ValueError("A valid email address is required.")

    return {
        "name": name.title(),
        "email": email
    }


def import_customers(input_file, output_file):
    input_path = Path(input_file)
    output_path = Path(output_file)

    with input_path.open("r", encoding="utf-8") as file:
        records = json.load(file)

    if not isinstance(records, list):
        raise ValueError("The JSON file must contain a list of customers.")

    accepted = []
    rejected = []

    for index, record in enumerate(records, start=1):
        try:
            accepted.append(clean_customer(record))
        except (AttributeError, TypeError, ValueError) as error:
            rejected.append({
                "record_number": index,
                "reason": str(error)
            })

    report = {
        "accepted_count": len(accepted),
        "rejected_count": len(rejected),
        "customers": accepted,
        "rejected_records": rejected
    }

    with output_path.open("w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    return report


try:
    result = import_customers("customers.json", "import_report.json")
    print(result)
except FileNotFoundError:
    print("Import file was not found.")
except json.JSONDecodeError:
    print("The input file contains invalid JSON.")
except PermissionError:
    print("The application does not have permission to access a file.")
except OSError as error:
    print("A file system error occurred:", error)
```

**How a company uses this:** Data integration teams build import jobs like
this when moving records between CRM, billing, and customer-support systems.
A real importer should also use file-size limits, schema validation,
idempotency, secure storage, structured logs, and database transactions.
For large files, process records in batches rather than loading everything
into memory.

**Suggested project structure:**

```text
customer_importer/
├── app/
│   ├── __init__.py
│   ├── importer.py
│   ├── validators.py
│   └── reporting.py
├── data/
│   └── customers.json
├── tests/
│   └── test_validators.py
├── .venv/
├── requirements.txt
└── main.py
```

Use a virtual environment for the project:

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

Install required packages and record dependencies:

```bash
pip install pytest
pip freeze > requirements.txt
```

## 38.4 Day 4 — Classes and Objects in a University Management Platform

**Industry scenario:** A university portal manages students, courses, and
enrolments. Each student has their own information, while many students can
share the same course catalogue.

Concepts used:

- Classes and objects to model university entities.
- `__init__()` to initialize valid objects.
- `self` to access the current object's data.
- Instance attributes for each student's information.
- Class attributes for information shared by all students.
- Methods to perform actions on the objects.

```python
class Student:
    university_name = "Example University"

    def __init__(self, registration_number, name, department):
        if not registration_number:
            raise ValueError("Registration number is required.")

        if not name.strip():
            raise ValueError("Student name is required.")

        self.registration_number = registration_number
        self.name = name.strip()
        self.department = department
        self.enrolled_courses = []

    def enroll(self, course_name):
        if course_name not in self.enrolled_courses:
            self.enrolled_courses.append(course_name)

    def display_profile(self):
        return {
            "registration_number": self.registration_number,
            "name": self.name,
            "department": self.department,
            "university": self.university_name,
            "courses": self.enrolled_courses
        }


student_one = Student("FA24-101", "Ali", "Artificial Intelligence")
student_two = Student("FA24-102", "Hira", "Computer Science")

student_one.enroll("Python Programming")
student_one.enroll("Database Systems")
student_two.enroll("Database Systems")

print(student_one.display_profile())
print(student_two.display_profile())
```

**How a company or institution uses this:** A university portal can use
domain objects to represent students and their enrolments. In a larger
application, database models and service classes would handle persistence,
permissions, registration rules, and transactions. The example keeps the
data in memory to make the OOP concepts easy to understand.

## 38.5 Day 5 — The Four OOP Pillars in a Banking and Payment Platform

**Industry scenario:** A financial application supports multiple account
types and payment methods. It needs to protect account state and provide a
common way to request a payment.

Concepts used:

- Encapsulation to protect account balance.
- Inheritance to share common account behavior.
- Polymorphism to process different payment types through one interface.
- Abstraction to define what every payment provider must implement.
- Method overriding to customize behavior in child classes.

```python
from abc import ABC, abstractmethod


class BankAccount:
    def __init__(self, owner, opening_balance=0):
        if opening_balance < 0:
            raise ValueError("Opening balance cannot be negative.")

        self.owner = owner
        self.__balance = opening_balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be greater than zero.")

        self.__balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be greater than zero.")

        if amount > self.__balance:
            raise ValueError("Insufficient funds.")

        self.__balance -= amount

    def get_balance(self):
        return self.__balance


class SavingsAccount(BankAccount):
    def __init__(self, owner, opening_balance=0, interest_rate=0.05):
        super().__init__(owner, opening_balance)
        self.interest_rate = interest_rate

    def calculate_interest(self):
        return self.get_balance() * self.interest_rate


class Payment(ABC):
    @abstractmethod
    def process(self, amount):
        pass


class CardPayment(Payment):
    def process(self, amount):
        return f"Card payment request created for {amount:.2f}"


class WalletPayment(Payment):
    def process(self, amount):
        return f"Wallet payment request created for {amount:.2f}"


def checkout(payment_method, amount):
    if amount <= 0:
        raise ValueError("Payment amount must be positive.")

    return payment_method.process(amount)


account = SavingsAccount("Ayesha", 10000)
account.deposit(2000)
account.withdraw(1500)

payment_methods = [CardPayment(), WalletPayment()]

for method in payment_methods:
    print(checkout(method, 2500))

print("Account balance:", account.get_balance())
print("Estimated interest:", account.calculate_interest())
```

**How a company uses this:** Banking and payment software uses clear
interfaces and separate implementations for different account or payment
types. The example only creates a payment request message; it does not
charge a card or transfer money. Real payment processing must use a
provider's secure API, verified webhooks, idempotency keys, transaction
records, reconciliation, and strict security controls. Never store raw
card numbers or CVV values in application code or logs.

## 38.6 Day 6 — Instance, Class, Static Methods, Overriding, and `super()` in an HR Platform

**Industry scenario:** An HR platform stores different employee categories.
Each employee has personal information, while the company name is shared.
Salary validation is independent of a particular employee object.

Concepts used:

- Instance methods to read or update one employee.
- Class methods to change shared company information.
- Static methods to validate values.
- Method overriding to customize employee behavior.
- `super()` to reuse parent initialization and behavior.

```python
class Employee:
    company_name = "Northstar Technologies"

    def __init__(self, employee_id, name, basic_salary):
        if not self.is_valid_salary(basic_salary):
            raise ValueError("Salary must be greater than zero.")

        self.employee_id = employee_id
        self.name = name
        self.basic_salary = basic_salary

    def calculate_monthly_salary(self):
        return self.basic_salary

    def display_details(self):
        return {
            "employee_id": self.employee_id,
            "name": self.name,
            "company": self.company_name,
            "monthly_salary": self.calculate_monthly_salary()
        }

    @classmethod
    def change_company_name(cls, new_name):
        if not new_name.strip():
            raise ValueError("Company name cannot be empty.")

        cls.company_name = new_name.strip()

    @staticmethod
    def is_valid_salary(amount):
        return isinstance(amount, (int, float)) and amount > 0


class FullTimeEmployee(Employee):
    def __init__(self, employee_id, name, basic_salary, allowance):
        super().__init__(employee_id, name, basic_salary)
        self.allowance = allowance

    def calculate_monthly_salary(self):
        return self.basic_salary + self.allowance


class PartTimeEmployee(Employee):
    def __init__(self, employee_id, name, hourly_rate, hours_worked):
        super().__init__(employee_id, name, hourly_rate)
        self.hours_worked = hours_worked

    def calculate_monthly_salary(self):
        return self.basic_salary * self.hours_worked


Employee.change_company_name("Northstar Digital")

employees = [
    FullTimeEmployee(201, "Hassan", 100000, 15000),
    PartTimeEmployee(202, "Mariam", 1500, 40)
]

for employee in employees:
    print(employee.display_details())
```

**How a company uses this:** HR and payroll systems can use shared employee
behavior with different salary calculations. Real payroll calculations
must account for approved working hours, overtime, deductions, tax rules,
currency precision, and local employment policies. These rules should be
tested and reviewed rather than placed in one large class.

## 38.7 Day 7 — Integrated Project: Library Inventory and Lending Platform

**Industry scenario:** A school, university, or public library needs to
manage its book catalogue. Staff members can add books, search for books,
lend available books, and accept returns. The application saves records
between runs.

Concepts used:

- Dictionaries and lists to manage records.
- Functions and methods to organize operations.
- Classes and objects to model books and the library.
- Encapsulation to protect book availability.
- Inheritance to create specialized library items.
- Exception handling to deal with invalid operations.
- JSON and file handling to save and load data.

```python
import json
from pathlib import Path


class LibraryItem:
    def __init__(self, item_id, title):
        if not item_id or not title.strip():
            raise ValueError("Item ID and title are required.")

        self.item_id = item_id
        self.title = title.strip()


class Book(LibraryItem):
    def __init__(self, item_id, title, author, available=True):
        super().__init__(item_id, title)
        self.author = author
        self.__available = available

    def borrow(self):
        if not self.__available:
            raise ValueError("This book is already borrowed.")

        self.__available = False

    def return_book(self):
        if self.__available:
            raise ValueError("This book is already available.")

        self.__available = True

    def is_available(self):
        return self.__available

    def to_dict(self):
        return {
            "item_id": self.item_id,
            "title": self.title,
            "author": self.author,
            "available": self.__available
        }


class Library:
    def __init__(self, storage_file="library.json"):
        self.storage_file = Path(storage_file)
        self.books = {}
        self.load_books()

    def add_book(self, book):
        if book.item_id in self.books:
            raise ValueError("A book with this ID already exists.")

        self.books[book.item_id] = book
        self.save_books()

    def search_book(self, search_term):
        search_term = search_term.strip().lower()

        return [
            book
            for book in self.books.values()
            if search_term in book.title.lower()
            or search_term in book.author.lower()
        ]

    def borrow_book(self, item_id):
        if item_id not in self.books:
            raise KeyError("Book was not found.")

        self.books[item_id].borrow()
        self.save_books()

    def return_book(self, item_id):
        if item_id not in self.books:
            raise KeyError("Book was not found.")

        self.books[item_id].return_book()
        self.save_books()

    def save_books(self):
        data = [
            book.to_dict()
            for book in self.books.values()
        ]

        temporary_file = self.storage_file.with_suffix(".tmp")

        with temporary_file.open("w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

        temporary_file.replace(self.storage_file)

    def load_books(self):
        if not self.storage_file.exists():
            return

        try:
            with self.storage_file.open("r", encoding="utf-8") as file:
                records = json.load(file)

            for record in records:
                book = Book(
                    record["item_id"],
                    record["title"],
                    record["author"],
                    record["available"]
                )
                self.books[book.item_id] = book

        except (json.JSONDecodeError, KeyError, TypeError) as error:
            raise ValueError("Library data is invalid.") from error


library = Library()

try:
    library.add_book(
        Book("B101", "Python for Beginners", "John Smith")
    )

    library.borrow_book("B101")

    for book in library.search_book("python"):
        print(book.to_dict())

except (ValueError, KeyError, OSError) as error:
    print("Library operation failed:", error)
```

**How a company or institution uses this:** This is a small domain
application demonstrating how the seven-day topics work together. A real
library platform would normally use a relational database, user accounts,
staff permissions, lending history, due dates, late-fee rules, audit logs,
automated tests, and an API for its web or mobile application. JSON storage
is suitable for this learning exercise, not for concurrent multi-user
production use.

---

# 39. Production Engineering: How These Examples Become Real Services

The previous examples demonstrate business logic. A professional team
builds additional layers around that logic.

## 39.1 Typical Backend Request Flow

```text
Web or Mobile Client
        |
        v
      API Route
        |
        v
Authentication and Authorization
        |
        v
Input Validation
        |
        v
Business Logic / Service Layer
        |
        v
Database Transaction
        |
        v
Response to Client
        |
        +------> Logs and Monitoring
        |
        +------> Background Job (if required)
```

For example, when a customer places an order:

1. The API receives the order request.
2. Authentication identifies the customer.
3. Validation checks product IDs and quantities.
4. The order service checks product prices and stock.
5. A database transaction reserves stock and creates the order.
6. The payment provider is contacted through a secure integration.
7. The customer receives an order status.
8. Logs and metrics help the engineering team investigate failures.

## 39.2 Recommended Production Project Structure

```text
ecommerce_backend/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── api/
│   │   ├── routes/
│   │   └── schemas/
│   ├── models/
│   ├── services/
│   ├── repositories/
│   ├── core/
│   │   ├── config.py
│   │   └── security.py
│   └── utils/
├── tests/
│   ├── unit/
│   └── integration/
├── migrations/
├── requirements.txt
├── .env.example
├── .gitignore
├── Dockerfile
└── README.md
```

**Why this structure matters:**

- `api/` handles HTTP requests and response formats.
- `schemas/` validates incoming and outgoing data.
- `models/` represents application and database entities.
- `services/` contains business rules.
- `repositories/` handles database access.
- `core/` contains configuration and security-related setup.
- `tests/` contains automated tests.
- `migrations/` tracks database schema changes.

Small learning projects do not need all these folders. Introduce the
structure as the application grows.

## 39.3 Production Checklist

Before calling a Python project production-ready, consider the following:

- [ ] Validate all data received from users and external services.
- [ ] Keep passwords, API keys, and database credentials out of source code.
- [ ] Use a database appropriate for the workload.
- [ ] Use transactions for related database changes.
- [ ] Handle errors without exposing internal details or secrets.
- [ ] Add structured logging and monitoring.
- [ ] Write unit and integration tests.
- [ ] Add authorization checks for protected operations.
- [ ] Protect against duplicate requests where operations must be idempotent.
- [ ] Review dependencies and apply security updates.
- [ ] Use Git branches and code reviews.
- [ ] Automate tests and deployment with CI/CD.
- [ ] Back up important data and test restoration.
- [ ] Document setup, environment variables, and API behavior.

## 39.4 What to Learn After This Seven-Day Plan

The seven-day plan gives you a foundation. A practical next learning path is:

1. **Intermediate Python:** comprehensions, generators, decorators,
   iterators, context managers, type hints, and dataclasses.
2. **Testing:** `pytest`, fixtures, mocking, and test coverage.
3. **Databases:** SQL, PostgreSQL or MySQL, indexes, relationships, and
   transactions.
4. **Backend APIs:** FastAPI or Django, HTTP methods, status codes,
   validation, authentication, and authorization.
5. **Engineering tools:** Git, GitHub, Ruff, Black, logging, and Docker.
6. **Deployment:** environment variables, CI/CD, cloud hosting, monitoring,
   and backups.
7. **System design basics:** caching, queues, background jobs, rate limits,
   scalability, and reliability.

**Learning goal:** Do not only memorize what a Python feature does. Be able
to explain which business problem it solves, where it belongs in an
application, how you would test it, and what can go wrong when real users
depend on it.
