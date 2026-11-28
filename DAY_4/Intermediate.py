# Question 1 Create a class named "BankAccount" with "account_holder" and "balance" attributes. Add methods to deposit, withdraw, and display the current balance.

class BankAccount:

    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("Deposit Successful:", amount)
        else:
            print("Invalid Amount")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid Amount")
        elif amount <= self.balance:
            self.balance -= amount
            print("Withdrawal Successful:", amount)
        else:
            print("Insufficient Balance")

    def display_balance(self):
        print("Account Holder:", self.account_holder)
        print("Current Balance:", self.balance)


account1 = BankAccount("Ali", 50000)

account1.deposit(10000)
account1.withdraw(5000)
account1.display_balance()



# Question 2 Create a class named "Student" with "name" and "marks" attributes. Add methods to calculate the grade and display student results.

class Student:

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def calculate_grade(self):
        if self.marks >= 90:
            return "A+"
        elif self.marks >= 80:
            return "A"
        elif self.marks >= 70:
            return "B"
        elif self.marks >= 60:
            return "C"
        elif self.marks >= 50:
            return "D"
        else:
            return "F"

    def display_result(self):
        print("Name:", self.name)
        print("Marks:", self.marks)
        print("Grade:", self.calculate_grade())


student1 = Student("Ahmed", 85)

student1.display_result()


# Question 3  Create a class named "Mobile" with attributes "brand", "model", and "battery". Add methods to make a call, charge the battery, and display mobile information.

class Mobile:

    def __init__(self, brand, model, battery):
        self.brand = brand
        self.model = model
        self.battery = battery

    def make_call(self):
        if self.battery >= 5:
            self.battery -= 5
            print("Calling...")
        else:
            print("Low Battery")

    def charge_battery(self, amount):
        self.battery = min(100, self.battery + amount)
        print("Battery Charged:", self.battery, "%")

    def display_info(self):
        print("Brand:", self.brand)
        print("Model:", self.model)
        print("Battery:", self.battery, "%")


mobile1 = Mobile("Samsung", "S24", 50)

mobile1.display_info()
mobile1.make_call()
mobile1.charge_battery(30)
mobile1.display_info()


# Question 4 Create a class named "Employee" with "name", "salary", and "department" attributes. Add a method to calculate an annual salary and another method to display employee details.

class Employee:

    def __init__(self, name, salary, department):
        self.name = name
        self.salary = salary
        self.department = department

    def calculate_annual_salary(self):
        return self.salary * 12

    def display_details(self):
        print("Name:", self.name)
        print("Monthly Salary:", self.salary)
        print("Annual Salary:", self.calculate_annual_salary())
        print("Department:", self.department)


employee1 = Employee("Ali", 80000, "IT")

employee1.display_details()

# Question 5 Create a class named "Car" with a class attribute "wheels = 4" and instance attributes "brand" and "model". Create three objects and display their information.

class Car:

    wheels = 4

    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def display_info(self):
        print("Brand:", self.brand)
        print("Model:", self.model)
        print("Wheels:", self.wheels)


car1 = Car("Toyota", "Corolla")
car2 = Car("Honda", "Civic")
car3 = Car("Suzuki", "Alto")

car1.display_info()
print()
car2.display_info()
print()
car3.display_info()








