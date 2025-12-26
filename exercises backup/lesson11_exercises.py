# Lesson 11 Exercises: Object-Oriented Programming
# =================================================

"""
Complete these exercises after studying lesson11_oop_classes.py
Practice creating classes, objects, inheritance, and OOP concepts.
"""

print("="*50)
print("LESSON 11 EXERCISES")
print("="*50)

# Exercise 1: Basic Class
# -----------------------
print("\n--- Exercise 1: Basic Class ---")
# TODO: Create a Person class with name and age attributes
# TODO: Add __init__ method
# TODO: Create 2 person objects




# Exercise 2: Instance Method
# ---------------------------
print("\n--- Exercise 2: Instance Method ---")
# TODO: Add introduce() method to Person class
# TODO: Should print "Hi, I'm [name] and I'm [age] years old"
# TODO: Call the method




# Exercise 3: Rectangle Class
# ---------------------------
print("\n--- Exercise 3: Rectangle Class ---")
# TODO: Create Rectangle class with width and height
# TODO: Add area() method
# TODO: Add perimeter() method
# TODO: Test with rectangle(5, 3)




# Exercise 4: Circle Class
# ------------------------
print("\n--- Exercise 4: Circle Class ---")
# TODO: Create Circle class with radius
# TODO: Add area() method (π * r²)
# TODO: Add circumference() method (2 * π * r)
# TODO: Use pi = 3.14159




# Exercise 5: BankAccount Class
# -----------------------------
print("\n--- Exercise 5: BankAccount Class ---")
# TODO: Create BankAccount class
# TODO: Attributes: account_number, balance
# TODO: Methods: deposit(amount), withdraw(amount), get_balance()
# TODO: Test the methods




# Exercise 6: Student Class
# -------------------------
print("\n--- Exercise 6: Student Class ---")
# TODO: Create Student class
# TODO: Attributes: name, grades (list)
# TODO: Methods: add_grade(grade), get_average()
# TODO: Add 3 grades and calculate average




# Exercise 7: Class Attribute
# ---------------------------
print("\n--- Exercise 7: Class Attribute ---")
# TODO: Create Dog class
# TODO: Class attribute: species = "Canis familiaris"
# TODO: Instance attributes: name, age
# TODO: Show that species is shared by all instances




# Exercise 8: String Representation
# ---------------------------------
print("\n--- Exercise 8: String Representation ---")
# TODO: Create Book class with title, author, pages
# TODO: Add __str__ method
# TODO: Add __repr__ method
# TODO: Print a book object




# Exercise 9: Inheritance
# -----------------------
print("\n--- Exercise 9: Inheritance ---")
# TODO: Create Animal class with name and sound
# TODO: Add make_sound() method
# TODO: Create Dog class that inherits from Animal
# TODO: Override make_sound() to print "Woof!"




# Exercise 10: Super() Usage
# --------------------------
print("\n--- Exercise 10: Super() Usage ---")
# TODO: Create Vehicle class with brand
# TODO: Create Car class that inherits from Vehicle
# TODO: Car adds model attribute
# TODO: Use super().__init__() in Car




# Exercise 11: Private Attributes
# -------------------------------
print("\n--- Exercise 11: Private Attributes ---")
# TODO: Create Account class
# TODO: Private attribute: __balance
# TODO: Methods to access/modify: get_balance(), deposit(), withdraw()
# TODO: Show that __balance can't be accessed directly




# Exercise 12: Property Decorator
# -------------------------------
print("\n--- Exercise 12: Property Decorator ---")
# TODO: Create Temperature class
# TODO: Private attribute: __celsius
# TODO: Use @property for celsius getter
# TODO: Use @celsius.setter for validation




# Exercise 13: Multiple Objects
# -----------------------------
print("\n--- Exercise 13: Multiple Objects ---")
# TODO: Create Car class with make, model, year
# TODO: Create a list of 3 car objects
# TODO: Print information for each car




# Exercise 14: Class Method
# -------------------------
print("\n--- Exercise 14: Class Method ---")
# TODO: Create Counter class
# TODO: Class attribute: count = 0
# TODO: Increment count in __init__
# TODO: Add @classmethod get_count() to return count




# Exercise 15: Static Method
# --------------------------
print("\n--- Exercise 15: Static Method ---")
# TODO: Create MathOperations class
# TODO: Add @staticmethod add(a, b)
# TODO: Add @staticmethod multiply(a, b)
# TODO: Call without creating instance




# Exercise 16: Magic Methods
# --------------------------
print("\n--- Exercise 16: Magic Methods ---")
# TODO: Create Point class with x, y
# TODO: Add __add__ to add two points
# TODO: Add __eq__ to compare points
# TODO: Test with point1 + point2




# Exercise 17: Shopping Cart
# --------------------------
print("\n--- Exercise 17: Shopping Cart ---")
# TODO: Create Product class (name, price)
# TODO: Create ShoppingCart class
# TODO: Methods: add_item(), remove_item(), get_total()
# TODO: Test by adding products




# Exercise 18: Library System
# ---------------------------
print("\n--- Exercise 18: Library System ---")
# TODO: Create Book class (title, author, isbn)
# TODO: Create Library class
# TODO: Methods: add_book(), find_by_title(), list_books()




# Exercise 19: Polymorphism
# -------------------------
print("\n--- Exercise 19: Polymorphism ---")
# TODO: Create Shape class with area() method
# TODO: Create Rectangle and Circle classes inheriting from Shape
# TODO: Override area() in each
# TODO: Create list of shapes and print areas




# Exercise 20: Composition
# ------------------------
print("\n--- Exercise 20: Composition ---")
# TODO: Create Engine class with horsepower
# TODO: Create Car class with an Engine object
# TODO: Demonstrate composition (Car has-a Engine)




# BONUS Exercise 21: Employee Management
# --------------------------------------
print("\n--- BONUS Exercise 21: Employee Management ---")
# TODO: Create Employee class (name, salary, department)
# TODO: Methods: give_raise(percentage), __str__
# TODO: Create Company class to manage multiple employees
# TODO: Add methods: hire(), fire(), total_payroll()




# BONUS Exercise 22: Game Character
# ---------------------------------
print("\n--- BONUS Exercise 22: Game Character ---")
# TODO: Create Character class
# TODO: Attributes: name, health, attack_power
# TODO: Methods: attack(target), take_damage(damage), is_alive()
# TODO: Create 2 characters and simulate battle




# BONUS Exercise 23: Todo List Manager
# ------------------------------------
print("\n--- BONUS Exercise 23: Todo List Manager ---")
# TODO: Create Task class (title, description, completed)
# TODO: Create TodoList class
# TODO: Methods: add_task(), complete_task(), list_pending()
# TODO: Test the system




print("\n" + "="*50)
print("Phenomenal! Continue to lesson12_file_handling.py")
print("="*50)
