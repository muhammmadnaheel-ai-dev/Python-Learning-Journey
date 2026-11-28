# Question 1 Create a class named "Student" with private attributes "name" and "marks". Create getter and setter methods to access and update student information.

class Student:
    def __init__(self, name, marks):
        self.__name = name
        self.__marks = marks

    def get_name(self):
        return self.__name

    def set_name(self, name):
        self.__name = name

    def get_marks(self):
        return self.__marks

    def set_marks(self, marks):
        if 0 <= marks <= 100:
            self.__marks = marks
        else:
            print("Invalid marks!")


student1 = Student("Naheel", 85)

print(student1.get_name())
print(student1.get_marks())

student1.set_marks(95)

print(student1.get_marks())

# Question 2 Create a parent class named "Animal" with a method "eat()". Create a child class named "Dog" that inherits from "Animal" and has its own method "bark()".
class Animal:
    def eat(self):
        print("Animal is eating")


class Dog(Animal):
    def bark(self):
        print("Dog is barking")


dog1 = Dog()

dog1.eat()
dog1.bark()

# Question 3 Create a parent class named "Vehicle" with a method "start()". Create child classes "Car" and "Bike" that override the "start()" method.
class Vehicle:
    def start(self):
        print("Vehicle is starting")


class Car(Vehicle):
    def start(self):
        print("Car is starting with a key")


class Bike(Vehicle):
    def start(self):
        print("Bike is starting with a button")


car1 = Car()
bike1 = Bike()

car1.start()
bike1.start()

# Question 4 Create classes "Dog", "Cat", and "Cow", each having a method named "sound()". Call the same method using different objects.

class Dog:
    def sound(self):
        print("Dog says Woof")


class Cat:
    def sound(self):
        print("Cat says Meow")


class Cow:
    def sound(self):
        print("Cow says Moo")


animals = [Dog(), Cat(), Cow()]

for animal in animals:
    animal.sound()


# Question 5 Create an abstract class named "Shape" with an abstract method "area()". Create child classes "Rectangle" and "Circle" that implement the "area()" method.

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


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius ** 2


rectangle = Rectangle(10, 5)
circle = Circle(7)

print(rectangle.area())
print(circle.area())