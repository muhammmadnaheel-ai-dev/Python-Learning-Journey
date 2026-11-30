# Question 1  Create a parent class "Person" and child classes "Student" and "Teacher". Use "super()" to initialize common attributes. Add suitable instance, class, and static methods.

class Person:
    university = "COMSATS University"

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_info(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("University:", self.university)

    @classmethod
    def change_university(cls, new_name):
        cls.university = new_name

    @staticmethod
    def validate_age(age):
        return age > 0


class Student(Person):
    def __init__(self, name, age, roll_number):
        super().__init__(name, age)
        self.roll_number = roll_number

    def display_info(self):
        super().display_info()
        print("Roll Number:", self.roll_number)


class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    def display_info(self):
        super().display_info()
        print("Subject:", self.subject)


student1 = Student("Ali", 20, 101)
teacher1 = Teacher("Ahmed", 35, "Python")

print("Student Information:")
student1.display_info()

print("\nTeacher Information:")
teacher1.display_info()

print("\nValid Age:", Person.validate_age(20))

Person.change_university("FAST University")

student1.display_info()



# Question 2  Create a class "Product" with instance attributes "name" and "price", and a class attribute "discount". Add a class method to update the discount, a static method to validate prices, and an instance method to calculate the final price.

class Product:
    discount = 10

    def __init__(self, name, price):
        if self.validate_price(price):
            self.name = name
            self.price = price
        else:
            raise ValueError("Invalid Product Price")

    @classmethod
    def update_discount(cls, new_discount):
        if 0 <= new_discount <= 100:
            cls.discount = new_discount
        else:
            print("Invalid Discount")

    @staticmethod
    def validate_price(price):
        return price > 0

    def calculate_final_price(self):
        discount_amount = self.price * self.discount / 100
        final_price = self.price - discount_amount
        return final_price


product1 = Product("Laptop", 100000)

print("Product:", product1.name)
print("Original Price:", product1.price)
print("Final Price:", product1.calculate_final_price())

Product.update_discount(20)

print("Updated Final Price:", product1.calculate_final_price())




# Question 3 Create a parent class "Payment" with a method "process_payment()". Create child classes "CreditCardPayment", "JazzCashPayment", and "EasyPaisaPayment". Override the payment method and use "super()" where appropriate.

class LibraryItem:
    def __init__(self, title, item_id):
        self.title = title
        self.item_id = item_id

    def display_info(self):
        print("Title:", self.title)
        print("Item ID:", self.item_id)


class Book(LibraryItem):
    def __init__(self, title, item_id, author):
        super().__init__(title, item_id)
        self.author = author

    def display_info(self):
        super().display_info()
        print("Author:", self.author)


class Magazine(LibraryItem):
    def __init__(self, title, item_id, issue_number):
        super().__init__(title, item_id)
        self.issue_number = issue_number

    def display_info(self):
        super().display_info()
        print("Issue Number:", self.issue_number)


book1 = Book("Python Programming", 101, "John")

magazine1 = Magazine("Technology Today", 201, 15)

print("Book Information:")
book1.display_info()

print("\nMagazine Information:")
magazine1.display_info()


# Question 4 Online Payment System: Create a parent class "Payment" with a method "process_payment()". Create child classes "CreditCardPayment", "JazzCashPayment", and "EasyPaisaPayment". Override the payment method and use "super()" where appropriate.

class Payment:
    def __init__(self, amount):
        self.amount = amount

    def process_payment(self):
        print("Processing Payment")
        print("Amount:", self.amount)


class CreditCardPayment(Payment):
    def process_payment(self):
        super().process_payment()
        print("Payment through Credit Card Successful")


class JazzCashPayment(Payment):
    def process_payment(self):
        super().process_payment()
        print("Payment through JazzCash Successful")


class EasyPaisaPayment(Payment):
    def process_payment(self):
        super().process_payment()
        print("Payment through EasyPaisa Successful")


payment1 = CreditCardPayment(5000)
payment2 = JazzCashPayment(2000)
payment3 = EasyPaisaPayment(3000)

print("Credit Card:")
payment1.process_payment()

print("\nJazzCash:")
payment2.process_payment()

print("\nEasyPaisa:")
payment3.process_payment()



# Question 5  Create a parent class "Employee" with attributes "name" and "basic_salary". Create child classes "FullTimeEmployee" and "PartTimeEmployee". Use "super()", method overriding, and different methods to calculate salaries.


class Employee:
    def __init__(self, name, basic_salary):
        self.name = name
        self.basic_salary = basic_salary

    def calculate_salary(self):
        return self.basic_salary

    def display_info(self):
        print("Name:", self.name)
        print("Basic Salary:", self.basic_salary)


class FullTimeEmployee(Employee):
    def __init__(self, name, basic_salary, bonus):
        super().__init__(name, basic_salary)
        self.bonus = bonus

    def calculate_salary(self):
        return super().calculate_salary() + self.bonus

    def display_info(self):
        super().display_info()
        print("Bonus:", self.bonus)
        print("Total Salary:", self.calculate_salary())


class PartTimeEmployee(Employee):
    def __init__(self, name, basic_salary, working_hours):
        super().__init__(name, basic_salary)
        self.working_hours = working_hours

    def calculate_salary(self):
        return super().calculate_salary() * self.working_hours

    def display_info(self):
        super().display_info()
        print("Working Hours:", self.working_hours)
        print("Total Salary:", self.calculate_salary())


employee1 = FullTimeEmployee("Ali", 50000, 10000)

employee2 = PartTimeEmployee("Ahmed", 1000, 40)

print("Full Time Employee:")
employee1.display_info()

print("\nPart Time Employee:")
employee2.display_info()



















