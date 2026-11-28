# Question 1 Create a class named "Student" with attributes "name", "age", and "department". Create an object and display its information.
class Student:
    unversity = "CUI WaAH"
    def __init__(self, name, age, department):
        self.name = name
        self.age = age
        self.department = department


    def  display_info(self):
        print("Nmae :", self.name)
        print("Age :", self.age)
        print("Department :", self.department)
        print("University:", Student.unversity)

student1 = Student("Ali", 20, "AI")
student2 = Student("Naheel", 21, "CS")

student1.display_info()
student2.display_info()



# Question 2 Create a class named "Car" with attributes "brand", "model", and "color". Create two objects with different information.
class Car:

    def __init__(self, brand, model, color):
        self.brand = brand
        self.model = model
        self.color = color

    def display_info(self):
        print("Brand:", self.brand)
        print("Model:", self.model)
        print("Color:", self.color)


car1 = Car("Toyota", "Corolla", "White")
car2 = Car("Honda", "Civic", "Black")

car1.display_info()
print()
car2.display_info()


# Question 3 Create a class named "Calculator" with two attributes, "num1" and "num2". Create methods for addition, subtraction, multiplication, and division.

class Calculator:

    def __init__(self, num1, num2):
        self.num1 = num1
        self.num2 = num2

    def addition(self):
        print("Addition:", self.num1 + self.num2)

    def subtraction(self):
        print("Subtraction:", self.num1 - self.num2)

    def multiplication(self):
        print("Multiplication:", self.num1 * self.num2)

    def division(self):
        if self.num2 != 0:
            print("Division:", self.num1 / self.num2)
        else:
            print("Cannot divide by zero")


calc = Calculator(20, 10)

calc.addition()
calc.subtraction()
calc.multiplication()
calc.division()

# Question 4 Create a class named "Rectangle" with "length" and "width" attributes. Create methods to calculate its area and perimeter.

class Rectangle:

    def __init__(self, length, width):
        self.length = length
        self.width = width

    def calculate_area(self):
        print("Area:", self.length * self.width)

    def calculate_perimeter(self):
        print("Perimeter:", 2 * (self.length + self.width))


rectangle1 = Rectangle(10, 5)

rectangle1.calculate_area()
rectangle1.calculate_perimeter()

