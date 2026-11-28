class Book:

    def __init__(self, title, author, is_available=True):
        self.title = title
        self.author = author
        self.is_available = is_available

    def borrow_book(self):
        if self.is_available:
            self.is_available = False
            print("Book Borrowed Successfully")
        else:
            print("Book is Already Borrowed")

    def return_book(self):
        if not self.is_available:
            self.is_available = True
            print("Book Returned Successfully")
        else:
            print("Book is Already Available")

    def display_info(self):
        print("Title:", self.title)
        print("Author:", self.author)
        print("Available:", self.is_available)


book1 = Book("Python Programming", "John Smith")

book1.display_info()
book1.borrow_book()
book1.display_info()
book1.return_book()
book1.display_info()


# Question 2 Create a class named "ATM" with attributes "account_holder", "pin", and "balance". Add methods for PIN verification, checking balance, depositing money, and withdrawing money.

class ATM:

    def __init__(self, account_holder, pin, balance):
        self.account_holder = account_holder
        self.pin = pin
        self.balance = balance

    def verify_pin(self, entered_pin):
        return self.pin == entered_pin

    def check_balance(self, entered_pin):
        if self.verify_pin(entered_pin):
            print("Current Balance:", self.balance)
        else:
            print("Incorrect PIN")

    def deposit(self, entered_pin, amount):
        if self.verify_pin(entered_pin):
            if amount > 0:
                self.balance += amount
                print("Deposit Successful")
            else:
                print("Invalid Amount")
        else:
            print("Incorrect PIN")

    def withdraw(self, entered_pin, amount):
        if self.verify_pin(entered_pin):
            if amount <= 0:
                print("Invalid Amount")
            elif amount <= self.balance:
                self.balance -= amount
                print("Withdrawal Successful")
            else:
                print("Insufficient Balance")
        else:
            print("Incorrect PIN")


atm1 = ATM("Ali", 1234, 50000)

atm1.check_balance(1234)
atm1.deposit(1234, 10000)
atm1.withdraw(1234, 5000)
atm1.check_balance(1234)



# Question 3 Create a class named "Product" with attributes "name", "price", and "quantity". Add methods to calculate the total price and update product quantity.

class Product:

    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def calculate_total(self):
        return self.price * self.quantity

    def update_quantity(self, new_quantity):
        if new_quantity >= 0:
            self.quantity = new_quantity
            print("Quantity Updated")
        else:
            print("Invalid Quantity")

    def display_product(self):
        print("Product:", self.name)
        print("Price:", self.price)
        print("Quantity:", self.quantity)
        print("Total Price:", self.calculate_total())


product1 = Product("Laptop", 150000, 2)

product1.display_product()

product1.update_quantity(3)

product1.display_product()


# Question 4 Create a class named "Student" with attributes "name", "registration_number", and "marks". Add methods to calculate the average marks, determine the grade, and display the complete result.

class Student:

    def __init__(self, name, registration_number, marks):
        self.name = name
        self.registration_number = registration_number
        self.marks = marks

    def calculate_average(self):
        return sum(self.marks) / len(self.marks)

    def calculate_grade(self):
        average = self.calculate_average()

        if average >= 90:
            return "A+"
        elif average >= 80:
            return "A"
        elif average >= 70:
            return "B"
        elif average >= 60:
            return "C"
        elif average >= 50:
            return "D"
        else:
            return "F"

    def display_result(self):
        print("Name:", self.name)
        print("Registration Number:", self.registration_number)
        print("Marks:", self.marks)
        print("Average:", self.calculate_average())
        print("Grade:", self.calculate_grade())


student1 = Student("Ali", "FA23-BAI-001", [85, 90, 78, 88, 92])

student1.display_result()


# Question 5 Create a class named "Employee" with a constructor and methods to display employee details. Create at least five employee objects and display their information separately.
class Student:

    def __init__(self, name, registration_number, marks):
        self.name = name
        self.registration_number = registration_number
        self.marks = marks

    def calculate_average(self):
        return sum(self.marks) / len(self.marks)

    def calculate_grade(self):
        average = self.calculate_average()

        if average >= 90:
            return "A+"
        elif average >= 80:
            return "A"
        elif average >= 70:
            return "B"
        elif average >= 60:
            return "C"
        elif average >= 50:
            return "D"
        
        else:
            return "F"

    def display_result(self):
        print("Name:", self.name)
        print("Registration Number:", self.registration_number)
        print("Marks:", self.marks)
        print("Average:", self.calculate_average())
        print("Grade:", self.calculate_grade())


student1 = Student("Ali", "FA23-BAI-001", [85, 90, 78, 88, 92])

student1.display_result()




