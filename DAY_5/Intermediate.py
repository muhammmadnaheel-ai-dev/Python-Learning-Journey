# Querstion 1  Bank Account Encapsulation: Create a class named "BankAccount" with a private attribute "__balance". Add methods to deposit, withdraw, and check balance. Prevent users from directly modifying the balance.
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Amount deposited successfully")
        else:
            print("Invalid amount")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid amount")
        elif amount <= self.__balance:
            self.__balance -= amount
            print("Withdrawal successful")
        else:
            print("Insufficient balance")

    def check_balance(self):
        print("Balance:", self.__balance)


account = BankAccount(10000)

account.deposit(5000)
account.withdraw(2000)
account.check_balance()



#   Question 2 Create three classes: "Person", "Student", and "GraduateStudent". Inherit "Student" from "Person" and "GraduateStudent" from "Student". Add suitable attributes and methods to each class.


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_person(self):
        print("Name:", self.name)
        print("Age:", self.age)


class Student(Person):
    def __init__(self, name, age, student_id):
        super().__init__(name, age)
        self.student_id = student_id

    def display_student(self):
        print("Student ID:", self.student_id)


class GraduateStudent(Student):
    def __init__(self, name, age, student_id, research_topic):
        super().__init__(name, age, student_id)
        self.research_topic = research_topic

    def display_research(self):
        print("Research:", self.research_topic)


student = GraduateStudent("Naheel", 21, 101, "Artificial Intelligence")

student.display_person()
student.display_student()
student.display_research()



#   Question 3 Create a parent class named "Employee" and child classes "Manager", "Developer", and "Designer". Each child class should have its own additional attributes and methods.

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display(self):
        print("Name:", self.name)
        print("Salary:", self.salary)


class Manager(Employee):
    def manage_team(self):
        print(self.name, "is managing the team")


class Developer(Employee):
    def write_code(self):
        print(self.name, "is writing code")


class Designer(Employee):
    def design_ui(self):
        print(self.name, "is designing UI")


manager = Manager("Ali", 100000)
developer = Developer("Ahmed", 80000)
designer = Designer("Sara", 75000)

manager.display()
manager.manage_team()

developer.display()
developer.write_code()

designer.display()
designer.design_ui()


# Question 4 Create a parent class named "Payment" with a method "process_payment()". Create child classes "CreditCard", "PayPal", and "BankTransfer" that implement their own payment methods.
class Payment:
    def process_payment(self, amount):
        print("Processing payment:", amount)


class CreditCard(Payment):
    def process_payment(self, amount):
        print("Paid", amount, "using Credit Card")


class PayPal(Payment):
    def process_payment(self, amount):
        print("Paid", amount, "using PayPal")


class BankTransfer(Payment):
    def process_payment(self, amount):
        print("Paid", amount, "using Bank Transfer")


payments = [
    CreditCard(),
    PayPal(),
    BankTransfer()
]

for payment in payments:
    payment.process_payment(5000)


    # Question 5 Create an abstract class named "Employee" with abstract methods "calculate_salary()" and "display_details()". Implement these methods in "FullTimeEmployee" and "PartTimeEmployee".
from abc import ABC, abstractmethod


class Employee(ABC):

    @abstractmethod
    def calculate_salary(self):
        pass

    @abstractmethod
    def display_details(self):
        pass


class FullTimeEmployee(Employee):
    def __init__(self, name, monthly_salary):
        self.name = name
        self.monthly_salary = monthly_salary

    def calculate_salary(self):
        return self.monthly_salary

    def display_details(self):
        print("Name:", self.name)
        print("Salary:", self.calculate_salary())


class PartTimeEmployee(Employee):
    def __init__(self, name, hours, hourly_rate):
        self.name = name
        self.hours = hours
        self.hourly_rate = hourly_rate

    def calculate_salary(self):
        return self.hours * self.hourly_rate

    def display_details(self):
        print("Name:", self.name)
        print("Salary:", self.calculate_salary())


employees = [
    FullTimeEmployee("Ali", 80000),
    PartTimeEmployee("Ahmed", 100, 500)
]

for employee in employees:
    employee.display_details()
    