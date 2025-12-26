"""
LESSON 11: Object-Oriented Programming (OOP) - Classes and Objects
===================================================================
OOP organizes code into reusable objects with attributes and methods.
"""

# CREATING A CLASS
# ----------------
print("=== CREATING A CLASS ===")

class Dog:
    """A simple Dog class"""
    
    # Constructor (initializer)
    def __init__(self, name, age):
        self.name = name  # Instance attribute
        self.age = age
    
    # Instance method
    def bark(self):
        print(f"{self.name} says Woof!")
    
    def get_info(self):
        return f"{self.name} is {self.age} years old"

# Creating objects (instances)
dog1 = Dog("Buddy", 3)
dog2 = Dog("Max", 5)

print(dog1.get_info())
print(dog2.get_info())
dog1.bark()
dog2.bark()

# CLASS ATTRIBUTES
# ----------------
print("\n=== CLASS ATTRIBUTES ===")

class Cat:
    # Class attribute (shared by all instances)
    species = "Felis catus"
    
    def __init__(self, name, age):
        # Instance attributes (unique to each instance)
        self.name = name
        self.age = age
    
    def meow(self):
        print(f"{self.name} says Meow!")

cat1 = Cat("Whiskers", 2)
cat2 = Cat("Mittens", 4)

print(f"Cat1 species: {cat1.species}")
print(f"Cat2 species: {cat2.species}")
print(f"Cat species: {Cat.species}")

# INSTANCE METHODS, CLASS METHODS, AND STATIC METHODS
# ---------------------------------------------------
print("\n=== TYPES OF METHODS ===")

class Calculator:
    # Class attribute
    calculations_count = 0
    
    def __init__(self, name):
        self.name = name
    
    # Instance method (can access instance and class attributes)
    def add(self, a, b):
        Calculator.calculations_count += 1
        return a + b
    
    # Class method (can access class attributes, not instance attributes)
    @classmethod
    def get_calculations_count(cls):
        return cls.calculations_count
    
    # Static method (doesn't access instance or class attributes)
    @staticmethod
    def multiply(a, b):
        return a * b

calc = Calculator("MyCalc")
print(f"Addition: {calc.add(5, 3)}")
print(f"Multiplication: {Calculator.multiply(4, 5)}")
print(f"Total calculations: {Calculator.get_calculations_count()}")

# INHERITANCE
# -----------
print("\n=== INHERITANCE ===")

# Parent class (base class)
class Animal:
    def __init__(self, name, species):
        self.name = name
        self.species = species
    
    def make_sound(self):
        print(f"{self.name} makes a sound")
    
    def get_info(self):
        return f"{self.name} is a {self.species}"

# Child class (derived class)
class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name, "Dog")  # Call parent constructor
        self.breed = breed
    
    # Override parent method
    def make_sound(self):
        print(f"{self.name} barks!")
    
    # Add new method
    def fetch(self):
        print(f"{self.name} is fetching the ball")

class Cat(Animal):
    def __init__(self, name, color):
        super().__init__(name, "Cat")
        self.color = color
    
    def make_sound(self):
        print(f"{self.name} meows!")

# Create instances
dog = Dog("Buddy", "Golden Retriever")
cat = Cat("Whiskers", "Orange")

print(dog.get_info())
dog.make_sound()
dog.fetch()

print(cat.get_info())
cat.make_sound()

# ENCAPSULATION
# -------------
print("\n=== ENCAPSULATION ===")

class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.__balance = balance  # Private attribute (name mangling)
    
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited ${amount}. New balance: ${self.__balance}")
        else:
            print("Invalid deposit amount")
    
    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print(f"Withdrew ${amount}. New balance: ${self.__balance}")
        else:
            print("Insufficient funds or invalid amount")
    
    def get_balance(self):
        return self.__balance

account = BankAccount("Alice", 1000)
account.deposit(500)
account.withdraw(200)
print(f"Balance: ${account.get_balance()}")
# print(account.__balance)  # This would cause an error

# PROPERTIES AND GETTERS/SETTERS
# -------------------------------
print("\n=== PROPERTIES ===")

class Person:
    def __init__(self, name, age):
        self._name = name
        self._age = age
    
    # Getter
    @property
    def name(self):
        return self._name
    
    # Setter
    @name.setter
    def name(self, value):
        if isinstance(value, str) and len(value) > 0:
            self._name = value
        else:
            print("Invalid name")
    
    @property
    def age(self):
        return self._age
    
    @age.setter
    def age(self, value):
        if 0 <= value <= 150:
            self._age = value
        else:
            print("Invalid age")

person = Person("Alice", 25)
print(f"Name: {person.name}, Age: {person.age}")

person.name = "Bob"
person.age = 30
print(f"Name: {person.name}, Age: {person.age}")

person.age = -5  # Invalid
person.age = 200  # Invalid

# POLYMORPHISM
# ------------
print("\n=== POLYMORPHISM ===")

class Shape:
    def area(self):
        pass
    
    def perimeter(self):
        pass

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def area(self):
        return self.width * self.height
    
    def perimeter(self):
        return 2 * (self.width + self.height)

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    
    def area(self):
        return 3.14159 * self.radius ** 2
    
    def perimeter(self):
        return 2 * 3.14159 * self.radius

# Same method name, different implementation
shapes = [Rectangle(5, 3), Circle(4)]
for shape in shapes:
    print(f"Area: {shape.area():.2f}, Perimeter: {shape.perimeter():.2f}")

# MAGIC METHODS (DUNDER METHODS)
# ------------------------------
print("\n=== MAGIC METHODS ===")

class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
    
    # String representation
    def __str__(self):
        return f"'{self.title}' by {self.author}"
    
    def __repr__(self):
        return f"Book('{self.title}', '{self.author}', {self.pages})"
    
    # Length
    def __len__(self):
        return self.pages
    
    # Comparison
    def __eq__(self, other):
        return self.pages == other.pages
    
    def __lt__(self, other):
        return self.pages < other.pages

book1 = Book("Python Basics", "John Doe", 350)
book2 = Book("Advanced Python", "Jane Smith", 500)

print(book1)  # Uses __str__
print(repr(book1))  # Uses __repr__
print(f"Pages: {len(book1)}")  # Uses __len__
print(f"book1 < book2: {book1 < book2}")  # Uses __lt__

# COMPOSITION
# -----------
print("\n=== COMPOSITION ===")

class Engine:
    def __init__(self, horsepower):
        self.horsepower = horsepower
    
    def start(self):
        print(f"Engine with {self.horsepower}hp started")

class Car:
    def __init__(self, brand, horsepower):
        self.brand = brand
        self.engine = Engine(horsepower)  # Composition
    
    def start(self):
        print(f"{self.brand} starting...")
        self.engine.start()

car = Car("Toyota", 200)
car.start()

# ABSTRACT BASE CLASSES
# ---------------------
print("\n=== ABSTRACT BASE CLASSES ===")

from abc import ABC, abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def start(self):
        pass
    
    @abstractmethod
    def stop(self):
        pass

class Motorcycle(Vehicle):
    def start(self):
        print("Motorcycle started")
    
    def stop(self):
        print("Motorcycle stopped")

# vehicle = Vehicle()  # This would cause an error
bike = Motorcycle()
bike.start()
bike.stop()

# PRACTICAL EXAMPLES
# ------------------
print("\n=== PRACTICAL EXAMPLES ===")

# Example 1: Student management system
class Student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.grades = []
    
    def add_grade(self, grade):
        self.grades.append(grade)
    
    def get_average(self):
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)
    
    def __str__(self):
        return f"{self.name} (ID: {self.student_id})"

student = Student("Alice", "S001")
student.add_grade(85)
student.add_grade(92)
student.add_grade(78)
print(f"{student} - Average: {student.get_average():.2f}")

# Example 2: Shopping cart
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

class ShoppingCart:
    def __init__(self):
        self.items = []
    
    def add_item(self, product, quantity=1):
        self.items.append({"product": product, "quantity": quantity})
    
    def get_total(self):
        return sum(item["product"].price * item["quantity"] for item in self.items)
    
    def display(self):
        for item in self.items:
            product = item["product"]
            quantity = item["quantity"]
            print(f"{product.name} x{quantity} - ${product.price * quantity:.2f}")
        print(f"Total: ${self.get_total():.2f}")

cart = ShoppingCart()
cart.add_item(Product("Apple", 1.50), 3)
cart.add_item(Product("Banana", 0.75), 5)
cart.display()

# EXERCISES
# ----------
# 1. Create a Rectangle class with width, height, area(), and perimeter() methods
# 2. Create a Person class with name and age, and a method to check if adult (18+)
# 3. Create a BankAccount class with deposit, withdraw, and balance checking
# 4. Create a Library class that can add books, remove books, and search for books
# 5. Create Vehicle, Car, and Bike classes with inheritance
# 6. Create a Temperature class that can convert between C and F
# 7. Implement a simple game character class with health, attack, and defend methods
# 8. Create an Employee class with name, salary, and a method to give a raise
# 9. Implement a Stack class with push, pop, and peek methods
# 10. Create a TodoList class to add, remove, and display tasks

# Write your solutions below:
