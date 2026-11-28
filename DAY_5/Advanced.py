# Question 1 Create an ATM class using encapsulation. Keep PIN and balance private. Implement PIN verification, deposit, withdrawal, and balance checking with proper validation.
class ATM:
    def __init__(self, pin, balance):
        self.__pin = pin
        self.__balance = balance

    def verify_pin(self, entered_pin):
        return self.__pin == entered_pin

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Deposit successful")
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

    def check_balance(self, entered_pin):
        if self.verify_pin(entered_pin):
            print("Balance:", self.__balance)
        else:
            print("Incorrect PIN")


atm = ATM(1234, 50000)

if atm.verify_pin(1234):
    atm.deposit(5000)
    atm.withdraw(2000)
    atm.check_balance(1234)
else:
    print("Access denied")



# Question 2  Create a parent class "Person" and child classes "Student", "Teacher", and "Staff". Use inheritance to share common attributes and methods.

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)


class Student(Person):
    def __init__(self, name, age, roll_number):
        super().__init__(name, age)
        self.roll_number = roll_number

    def study(self):
        print(self.name, "is studying")


class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    def teach(self):
        print(self.name, "teaches", self.subject)


class Staff(Person):
    def __init__(self, name, age, department):
        super().__init__(name, age)
        self.department = department

    def work(self):
        print(self.name, "works in", self.department)


student = Student("Ahmed", 20, 101)
teacher = Teacher("Ali", 35, "Python")
staff = Staff("Sara", 30, "Administration")

student.display()
student.study()

teacher.display()
teacher.teach()

staff.display()
staff.work()


# Question 3  Create an abstract class "Shape" with an abstract method "calculate_area()". Implement it in "Circle", "Rectangle", and "Triangle". Use polymorphism to calculate the area of different shapes through a common interface.


from abc import ABC, abstractmethod


class Shape(ABC):

    @abstractmethod
    def calculate_area(self):
        pass


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def calculate_area(self):
        return 3.14 * self.radius ** 2


class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def calculate_area(self):
        return self.length * self.width


class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def calculate_area(self):
        return 0.5 * self.base * self.height


shapes = [
    Circle(5),
    Rectangle(10, 5),
    Triangle(8, 6)
]

for shape in shapes:
    print("Area:", shape.calculate_area())



# Question 4  Create a parent class "Vehicle" and child classes "Car", "Bike", and "Truck". Use inheritance, encapsulation, and method overriding to calculate rental costs differently for each vehicle.

class Vehicle:
    def __init__(self, name, daily_rate):
        self.name = name
        self.__daily_rate = daily_rate

    def get_daily_rate(self):
        return self.__daily_rate

    def calculate_rent(self, days):
        return self.__daily_rate * days


class Car(Vehicle):
    def calculate_rent(self, days):
        return super().calculate_rent(days) + 1000


class Bike(Vehicle):
    def calculate_rent(self, days):
        return super().calculate_rent(days) + 200


class Truck(Vehicle):
    def calculate_rent(self, days):
        return super().calculate_rent(days) + 3000


vehicles = [
    Car("Honda Civic", 5000),
    Bike("Honda CD70", 1000),
    Truck("Mazda Truck", 10000)
]

for vehicle in vehicles:
    print(vehicle.name)
    print("Rental cost:", vehicle.calculate_rent(3))




# Question 5 Create an abstract class "Payment" with an abstract method "pay()". Implement it in "CreditCardPayment", "JazzCashPayment", and "EasyPaisaPayment". Use polymorphism to process different payment methods through a common interface.

from abc import ABC, abstractmethod


class Payment(ABC):

    @abstractmethod
    def pay(self, amount):
        pass


class CreditCardPayment(Payment):
    def pay(self, amount):
        print("Paid", amount, "using Credit Card")


class JazzCashPayment(Payment):
    def pay(self, amount):
        print("Paid", amount, "using JazzCash")


class EasyPaisaPayment(Payment):
    def pay(self, amount):
        print("Paid", amount, "using EasyPaisa")


def process_payment(payment_method, amount):
    payment_method.pay(amount)


payment1 = CreditCardPayment()
payment2 = JazzCashPayment()
payment3 = EasyPaisaPayment()

process_payment(payment1, 5000)
process_payment(payment2, 3000)
process_payment(payment3, 2000)