# Question 1 Create a class named "Student" with attributes "name" and "age". Create an instance method "display_info()" to display student information.

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_info(self):
        print("Name:", self.name)
        print("Age:", self.age)


student1 = Student("Ali", 20)
student1.display_info()



# Question 2 Create a class named "Employee" with a class attribute "company = "ABC Company"". Create a class method to change the company name.

class Employee:
    company = "ABC Company"

    @classmethod
    def change_company(cls, new_name):
        cls.company = new_name

    @classmethod
    def display_company(cls):
        print("Company:", cls.company)


employee1 = Employee()

employee1.display_company()

Employee.change_company("XYZ Company")

employee1.display_company()


# Question 3 
class Calculator:

    @staticmethod
    def add(a, b):
        return a + b


result = Calculator.add(10, 20)

print("Sum:", result)


# Question 3 Create a class named "Calculator" with a static method "add(a, b)" that returns the sum of two numbers.

class Calculator:

    @staticmethod
    def add(a, b):
        return a + b


result = Calculator.add(10, 20)

print("Sum:", result)


# Question 4 Create a parent class "Animal" with a method "sound()". Create a child class "Dog" that overrides the "sound()" method.

class Animal:
    def sound(self):
        print("Animal makes a sound")


class Dog(Animal):
    def sound(self):
        print("Dog barks")


animal1 = Animal()
dog1 = Dog()

animal1.sound()
dog1.sound()


# Question 5  Create a parent class "Person" with attributes "name" and "age". Create a child class "Student" that uses "super()" to initialize parent attributes and adds a "roll_number" attribute.

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age


class Student(Person):
    def __init__(self, name, age, roll_number):
        super().__init__(name, age)
        self.roll_number = roll_number

    def display_info(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Roll Number:", self.roll_number)


student1 = Student("Ali", 20, 101)

student1.display_info()








