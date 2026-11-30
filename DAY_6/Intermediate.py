# Question 1 Create a class "Student" with instance attributes "name" and "marks", and a class attribute "university". Add instance, class, and static methods for displaying student information, changing the university name, and validating marks.

class Student:
    university = "COMSATS University"

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def display_info(self):
        print("Name:", self.name)
        print("Marks:", self.marks)
        print("University:", self.university)

    @classmethod
    def change_university(cls, new_name):
        cls.university = new_name

    @staticmethod
    def validate_marks(marks):
        if 0 <= marks <= 100:
            return True
        else:
            return False


student1 = Student("Ali", 85)

student1.display_info()

print("Valid Marks:", Student.validate_marks(85))

Student.change_university("UET University")

student1.display_info()


# Question 2 Create a parent class "Employee" with attributes "name" and "salary". Create a child class "Manager" that uses "super()" and adds a "department" attribute. Override the display method to show all information.

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display_info(self):
        print("Name:", self.name)
        print("Salary:", self.salary)


class Manager(Employee):
    def __init__(self, name, salary, department):
        super().__init__(name, salary)
        self.department = department

    def display_info(self):
        super().display_info()
        print("Department:", self.department)


manager1 = Manager("Ahmed", 100000, "IT")

manager1.display_info()


# Question 3 Create a class "BankAccount" with a class attribute "bank_name". Add a class method to change the bank name, an instance method to deposit money, and a static method to validate a deposit amount.

class BankAccount:
    bank_name = "National Bank"

    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    @classmethod
    def change_bank_name(cls, new_name):
        cls.bank_name = new_name

    def deposit(self, amount):
        if self.validate_deposit(amount):
            self.balance += amount
            print("Deposit Successful")
        else:
            print("Invalid Deposit Amount")

    @staticmethod
    def validate_deposit(amount):
        return amount > 0

    def display_balance(self):
        print("Owner:", self.owner)
        print("Bank:", self.bank_name)
        print("Balance:", self.balance)


account1 = BankAccount("Ali", 5000)

account1.display_balance()

account1.deposit(2000)

BankAccount.change_bank_name("HBL")

account1.display_balance()




# Question 4 reate a parent class "Vehicle" with a method "display_info()". Create child classes "Car" and "Bike" that override the method. Use "super()" to reuse the parent class functionality.

class Vehicle:
    def display_info(self):
        print("This is a vehicle")


class Car(Vehicle):
    def display_info(self):
        super().display_info()
        print("This is a car")
        print("Car has four wheels")


class Bike(Vehicle):
    def display_info(self):
        super().display_info()
        print("This is a bike")
        print("Bike has two wheels")


car1 = Car()
bike1 = Bike()

print("Car Information:")
car1.display_info()

print("\nBike Information:")
bike1.display_info()


# Question 5  Temperature Converter: Create a class named "Temperature" with static methods to convert Celsius to Fahrenheit and Fahrenheit to Celsius.

class Temperature:

    @staticmethod
    def celsius_to_fahrenheit(celsius):
        return (celsius * 9/5) + 32

    @staticmethod
    def fahrenheit_to_celsius(fahrenheit):
        return (fahrenheit - 32) * 5/9


print("Celsius to Fahrenheit:", Temperature.celsius_to_fahrenheit(37))

print("Fahrenheit to Celsius:", Temperature.fahrenheit_to_celsius(98.6))
















