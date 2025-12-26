"""
LESSON 15: Advanced Topics Overview
====================================
Introduction to advanced Python concepts and libraries.
"""

# DECORATORS
# ----------
print("=== DECORATORS ===")

# Function decorator
def timer_decorator(func):
    """Measure function execution time"""
    import time
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"{func.__name__} took {end - start:.4f} seconds")
        return result
    return wrapper

@timer_decorator
def slow_function():
    import time
    time.sleep(0.1)
    return "Done"

slow_function()

# Decorator with parameters
def repeat(times):
    def decorator(func):
        def wrapper(*args, **kwargs):
            for _ in range(times):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator

@repeat(3)
def greet(name):
    print(f"Hello, {name}!")

greet("Alice")

# GENERATORS
# ----------
print("\n=== GENERATORS ===")

# Generator function with yield
def count_up_to(n):
    count = 1
    while count <= n:
        yield count
        count += 1

# Generators are memory efficient
counter = count_up_to(5)
print(f"Generator object: {counter}")

for num in counter:
    print(num, end=" ")
print()

# Generator expression
squares = (x**2 for x in range(10))
print(f"Generator expression: {squares}")
print(f"First 5 squares: {list(squares)[:5]}")

# LAMBDA FUNCTIONS (Advanced)
# ---------------------------
print("\n=== LAMBDA FUNCTIONS ===")

# Sorting with complex keys
students = [
    {"name": "Alice", "grade": 85, "age": 20},
    {"name": "Bob", "grade": 92, "age": 19},
    {"name": "Charlie", "grade": 85, "age": 21}
]

# Sort by grade, then by age
sorted_students = sorted(students, key=lambda s: (s['grade'], s['age']), reverse=True)
print("Sorted students:")
for s in sorted_students:
    print(f"  {s['name']}: grade={s['grade']}, age={s['age']}")

# MAP, FILTER, REDUCE
# -------------------
print("\n=== MAP, FILTER, REDUCE ===")

# map() - apply function to all items
numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x**2, numbers))
print(f"Squared: {squared}")

# filter() - filter items based on condition
even = list(filter(lambda x: x % 2 == 0, numbers))
print(f"Even numbers: {even}")

# reduce() - reduce to single value
from functools import reduce
product = reduce(lambda x, y: x * y, numbers)
print(f"Product: {product}")

# LIST/DICT/SET COMPREHENSIONS (Advanced)
# ----------------------------------------
print("\n=== COMPREHENSIONS ===")

# Nested list comprehension
matrix = [[i*j for j in range(1, 4)] for i in range(1, 4)]
print(f"Matrix: {matrix}")

# Dictionary comprehension with condition
squares_dict = {x: x**2 for x in range(10) if x % 2 == 0}
print(f"Even squares dict: {squares_dict}")

# Set comprehension
unique_lengths = {len(word) for word in ["apple", "banana", "cherry", "date"]}
print(f"Unique word lengths: {unique_lengths}")

# CONTEXT MANAGERS (Advanced)
# ---------------------------
print("\n=== CUSTOM CONTEXT MANAGERS ===")

from contextlib import contextmanager

@contextmanager
def timer_context(name):
    import time
    start = time.time()
    print(f"Starting {name}")
    try:
        yield
    finally:
        end = time.time()
        print(f"{name} took {end - start:.4f} seconds")

with timer_context("My Operation"):
    import time
    time.sleep(0.1)

# REGULAR EXPRESSIONS
# -------------------
print("\n=== REGULAR EXPRESSIONS ===")

import re

text = "Contact us at support@example.com or sales@example.com"

# Find all email addresses
emails = re.findall(r'[\w\.-]+@[\w\.-]+\.\w+', text)
print(f"Emails found: {emails}")

# Replace pattern
censored = re.sub(r'\b\w+@\w+\.\w+\b', '[EMAIL]', text)
print(f"Censored: {censored}")

# Match groups
phone = "Call us at (555) 123-4567"
match = re.search(r'\((\d{3})\)\s(\d{3})-(\d{4})', phone)
if match:
    print(f"Area code: {match.group(1)}")
    print(f"Phone: {match.group(2)}-{match.group(3)}")

# THREADING (Introduction)
# ------------------------
print("\n=== THREADING ===")

import threading
import time

def worker(name, delay):
    print(f"Worker {name} starting")
    time.sleep(delay)
    print(f"Worker {name} finished")

# Create threads
threads = []
for i in range(3):
    t = threading.Thread(target=worker, args=(f"T{i}", 0.1))
    threads.append(t)
    t.start()

# Wait for all threads to complete
for t in threads:
    t.join()

print("All workers finished")

# WORKING WITH APIs (Requests)
# ----------------------------
print("\n=== API CONCEPTS ===")

# Note: requests library needs to be installed
# pip install requests

# Example structure (not executable without internet):
"""
import requests

response = requests.get('https://api.example.com/data')
if response.status_code == 200:
    data = response.json()
    print(data)
"""

print("API requests require 'requests' library")
print("Install with: pip install requests")

# DATA CLASSES (Python 3.7+)
# --------------------------
print("\n=== DATA CLASSES ===")

from dataclasses import dataclass

@dataclass
class Product:
    name: str
    price: float
    quantity: int = 0
    
    def total_value(self):
        return self.price * self.quantity

product = Product("Laptop", 999.99, 5)
print(f"Product: {product}")
print(f"Total value: ${product.total_value():.2f}")

# TYPE HINTS
# ----------
print("\n=== TYPE HINTS ===")

from typing import List, Dict, Optional, Union

def greet_all(names: List[str]) -> None:
    for name in names:
        print(f"Hello, {name}!")

def get_user_info(user_id: int) -> Dict[str, Union[str, int]]:
    return {"name": "Alice", "age": 25, "id": user_id}

def find_user(user_id: int) -> Optional[str]:
    users = {1: "Alice", 2: "Bob"}
    return users.get(user_id)

greet_all(["Alice", "Bob"])
user = get_user_info(123)
print(f"User: {user}")

# VIRTUAL ENVIRONMENTS
# --------------------
print("\n=== VIRTUAL ENVIRONMENTS ===")

print("""
Virtual environments isolate project dependencies:

# Create virtual environment
python -m venv myenv

# Activate (Windows)
myenv\\Scripts\\activate

# Activate (Mac/Linux)
source myenv/bin/activate

# Install packages
pip install package_name

# Freeze dependencies
pip freeze > requirements.txt

# Install from requirements
pip install -r requirements.txt

# Deactivate
deactivate
""")

# POPULAR THIRD-PARTY LIBRARIES
# ------------------------------
print("=== POPULAR LIBRARIES ===")

print("""
Data Science & Machine Learning:
- numpy: Numerical computing
- pandas: Data manipulation
- matplotlib: Data visualization
- scikit-learn: Machine learning
- tensorflow/pytorch: Deep learning

Web Development:
- flask: Lightweight web framework
- django: Full-featured web framework
- fastapi: Modern API framework
- requests: HTTP library

Testing:
- pytest: Testing framework
- unittest: Built-in testing
- coverage: Code coverage

Utilities:
- pillow: Image processing
- beautifulsoup4: Web scraping
- selenium: Browser automation
- click: CLI applications
""")

# BEST PRACTICES
# --------------
print("\n=== PYTHON BEST PRACTICES ===")

print("""
1. Code Style (PEP 8):
   - Use 4 spaces for indentation
   - Limit lines to 79 characters
   - Use snake_case for variables/functions
   - Use PascalCase for classes

2. Documentation:
   - Write docstrings for functions/classes
   - Use type hints
   - Comment complex logic

3. Error Handling:
   - Use specific exceptions
   - Don't catch Exception unless necessary
   - Use context managers for resources

4. Code Organization:
   - One class per file (generally)
   - Group related functions in modules
   - Use packages for large projects

5. Testing:
   - Write unit tests
   - Aim for high code coverage
   - Use test-driven development (TDD)

6. Version Control:
   - Use git for version control
   - Write clear commit messages
   - Use branches for features

7. Dependencies:
   - Use virtual environments
   - Pin dependency versions
   - Keep requirements.txt updated
""")

# PERFORMANCE TIPS
# ----------------
print("\n=== PERFORMANCE TIPS ===")

# 1. Use list comprehensions
# Slow
result = []
for i in range(1000):
    result.append(i**2)

# Fast
result = [i**2 for i in range(1000)]

# 2. Use generators for large datasets
def large_range(n):
    for i in range(n):
        yield i**2

# 3. Use built-in functions (they're optimized in C)
numbers = list(range(1000))
total = sum(numbers)  # Fast
# vs manual loop: slower

# 4. Use sets for membership testing
# Slow: if x in list_items  # O(n)
# Fast: if x in set_items   # O(1)

print("Performance: Use appropriate data structures")

# DEBUGGING TECHNIQUES
# --------------------
print("\n=== DEBUGGING ===")

# 1. Print statements
def calculate(x, y):
    print(f"Debug: x={x}, y={y}")  # Simple debugging
    result = x + y
    return result

# 2. Assert statements
def divide(a, b):
    assert b != 0, "Division by zero"
    return a / b

# 3. Python debugger (pdb)
print("""
import pdb

def buggy_function():
    x = 10
    y = 0
    pdb.set_trace()  # Breakpoint
    result = x / y
    return result
""")

# NEXT STEPS
# ----------
print("\n=== NEXT STEPS FOR LEARNING ===")

print("""
Beginner → Intermediate:
✓ Variables, data types, operators
✓ Control flow, loops, functions
✓ Data structures (lists, dicts, etc.)
✓ File handling, exceptions
✓ OOP basics

Intermediate → Advanced:
□ Advanced OOP (metaclasses, descriptors)
□ Async/await and concurrent programming
□ Database interaction (SQLite, PostgreSQL)
□ Web frameworks (Flask, Django)
□ Testing frameworks
□ Package distribution

Specialized Paths:
□ Data Science: pandas, numpy, jupyter
□ Machine Learning: scikit-learn, tensorflow
□ Web Development: Django, Flask, FastAPI
□ Automation: selenium, schedule, click
□ DevOps: Docker, CI/CD, testing

Practice Projects:
1. Todo list app with GUI (tkinter)
2. Web scraper
3. REST API
4. Data analysis project
5. Game (pygame)
6. Chatbot
7. Portfolio website
8. Automation scripts
9. Machine learning model
10. Personal project of your choice!
""")

# RESOURCES
# ---------
print("\n=== LEARNING RESOURCES ===")

print("""
Official Documentation:
- python.org/docs
- docs.python.org/3/tutorial

Interactive Learning:
- repl.it
- codecademy.com
- hackerrank.com
- leetcode.com

Books:
- "Python Crash Course" by Eric Matthes
- "Automate the Boring Stuff" by Al Sweigart
- "Fluent Python" by Luciano Ramalho

Video Courses:
- Coursera Python courses
- Udemy Python courses
- YouTube tutorials

Practice:
- codewars.com
- exercism.io
- projecteuler.net
""")

# EXERCISES
# ----------
# 1. Create a decorator that logs function calls
# 2. Write a generator for Fibonacci sequence
# 3. Use map/filter to process a list of numbers
# 4. Create a context manager for database connections
# 5. Write regex patterns to validate email, phone, URL
# 6. Implement a simple caching decorator
# 7. Create a class with type hints for all methods
# 8. Build a simple thread pool executor
# 9. Write comprehensions for complex data transformations
# 10. Create a mini project combining multiple concepts

# Write your solutions below:

print("\n" + "="*50)
print("CONGRATULATIONS!")
print("You've completed the Python course!")
print("Keep practicing and building projects!")
print("="*50)
