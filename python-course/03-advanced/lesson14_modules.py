"""
LESSON 14: Modules and Packages
================================
Organize code into reusable modules and packages.
"""

# IMPORTING MODULES
# -----------------
print("=== IMPORTING MODULES ===")

# Import entire module
import math
print(f"Pi: {math.pi}")
print(f"Square root of 16: {math.sqrt(16)}")

# Import specific items
from math import pi, sqrt, factorial
print(f"Pi: {pi}")
print(f"5! = {factorial(5)}")

# Import with alias
import math as m
print(f"Cosine of 0: {m.cos(0)}")

# Import everything (not recommended)
from math import *
print(f"Sin(90°): {sin(radians(90))}")

# BUILT-IN MODULES
# ----------------
print("\n=== BUILT-IN MODULES ===")

# 1. datetime - Date and time
from datetime import datetime, timedelta

now = datetime.now()
print(f"Current time: {now}")
print(f"Formatted: {now.strftime('%Y-%m-%d %H:%M:%S')}")

tomorrow = now + timedelta(days=1)
print(f"Tomorrow: {tomorrow.date()}")

# 2. random - Random numbers
import random

print(f"\nRandom integer (1-10): {random.randint(1, 10)}")
print(f"Random float: {random.random()}")
print(f"Random choice: {random.choice(['apple', 'banana', 'cherry'])}")

numbers = [1, 2, 3, 4, 5]
random.shuffle(numbers)
print(f"Shuffled list: {numbers}")

# 3. os - Operating system
import os

print(f"\nCurrent directory: {os.getcwd()}")
print(f"Directory exists: {os.path.exists('.')}")
print(f"Is file: {os.path.isfile('lesson14_modules.py')}")

# 4. sys - System-specific parameters
import sys

print(f"\nPython version: {sys.version}")
print(f"Platform: {sys.platform}")

# 5. collections - Specialized container datatypes
from collections import Counter, defaultdict, namedtuple

# Counter
words = ['apple', 'banana', 'apple', 'cherry', 'banana', 'apple']
count = Counter(words)
print(f"\nWord count: {count}")
print(f"Most common: {count.most_common(2)}")

# defaultdict
dd = defaultdict(int)
dd['a'] += 1
dd['b'] += 2
print(f"defaultdict: {dict(dd)}")

# namedtuple
Point = namedtuple('Point', ['x', 'y'])
p = Point(10, 20)
print(f"Point: {p}, x={p.x}, y={p.y}")

# 6. json - JSON handling
import json

data = {"name": "Alice", "age": 25, "city": "NYC"}
json_str = json.dumps(data)
print(f"\nJSON string: {json_str}")
parsed = json.loads(json_str)
print(f"Parsed: {parsed}")

# 7. re - Regular expressions
import re

text = "My phone number is 555-1234"
pattern = r'\d{3}-\d{4}'
match = re.search(pattern, text)
if match:
    print(f"\nFound phone: {match.group()}")

# 8. itertools - Iterator tools
from itertools import combinations, permutations, cycle

print(f"\nCombinations of [1,2,3]: {list(combinations([1,2,3], 2))}")
print(f"Permutations: {list(permutations([1,2,3], 2))}")

# CREATING CUSTOM MODULES
# ------------------------
print("\n=== CREATING CUSTOM MODULES ===")

# Create a custom module file
calculator_code = '''"""
Simple calculator module
"""

def add(a, b):
    """Add two numbers"""
    return a + b

def subtract(a, b):
    """Subtract b from a"""
    return a - b

def multiply(a, b):
    """Multiply two numbers"""
    return a * b

def divide(a, b):
    """Divide a by b"""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

# Module-level variable
VERSION = "1.0.0"

# Code that runs when module is imported
print(f"Calculator module loaded (v{VERSION})")
'''

with open('calculator.py', 'w') as f:
    f.write(calculator_code)

# Import custom module
import calculator

print(f"10 + 5 = {calculator.add(10, 5)}")
print(f"10 - 5 = {calculator.subtract(10, 5)}")
print(f"Module version: {calculator.VERSION}")

# MODULE ATTRIBUTES
# -----------------
print("\n=== MODULE ATTRIBUTES ===")

print(f"Module name: {calculator.__name__}")
print(f"Module doc: {calculator.__doc__}")
print(f"Module file: {calculator.__file__}")

# List all module contents
print(f"Module contents: {[item for item in dir(calculator) if not item.startswith('_')]}")

# __name__ == "__main__"
# ----------------------
print("\n=== __name__ ATTRIBUTE ===")

# Create module with main guard
module_with_main = '''
def greet(name):
    return f"Hello, {name}!"

def main():
    print("Running as main program")
    print(greet("World"))

if __name__ == "__main__":
    main()
'''

with open('greetings.py', 'w') as f:
    f.write(module_with_main)

# When imported, main() won't run
import greetings
print(greetings.greet("Alice"))

# PACKAGES
# --------
print("\n=== PACKAGES ===")

# Create a package structure
os.makedirs('mypackage', exist_ok=True)

# Create __init__.py
init_code = '''"""
My Package - A collection of utilities
"""

from .math_utils import add, multiply
from .string_utils import reverse_string, count_words

__version__ = "1.0.0"
__all__ = ['add', 'multiply', 'reverse_string', 'count_words']
'''

# Create math_utils.py
math_utils_code = '''
def add(a, b):
    return a + b

def multiply(a, b):
    return a * b

def power(a, b):
    return a ** b
'''

# Create string_utils.py
string_utils_code = '''
def reverse_string(s):
    return s[::-1]

def count_words(s):
    return len(s.split())

def to_uppercase(s):
    return s.upper()
'''

# Write package files
with open('mypackage/__init__.py', 'w') as f:
    f.write(init_code)

with open('mypackage/math_utils.py', 'w') as f:
    f.write(math_utils_code)

with open('mypackage/string_utils.py', 'w') as f:
    f.write(string_utils_code)

print("Created package structure:")
print("mypackage/")
print("  __init__.py")
print("  math_utils.py")
print("  string_utils.py")

# Import from package
import mypackage
print(f"\nUsing package: {mypackage.add(5, 3)}")
print(f"Reverse 'Python': {mypackage.reverse_string('Python')}")

# Import specific module from package
from mypackage import math_utils
print(f"Power: {math_utils.power(2, 3)}")

# RELATIVE IMPORTS (inside packages)
# ----------------------------------
print("\n=== RELATIVE IMPORTS ===")

# Inside a package module, you can use relative imports:
# from . import module_name  # same level
# from .. import module_name  # parent level
# from .subpackage import module_name  # subpackage

# Create example with subpackage
os.makedirs('mypackage/utils', exist_ok=True)

utils_init = '''
from .helpers import helper_function
'''

helpers_code = '''
def helper_function():
    return "Helper function called"
'''

with open('mypackage/utils/__init__.py', 'w') as f:
    f.write(utils_init)

with open('mypackage/utils/helpers.py', 'w') as f:
    f.write(helpers_code)

print("\nCreated subpackage:")
print("mypackage/")
print("  utils/")
print("    __init__.py")
print("    helpers.py")

# EXPLORING MODULE PATHS
# -----------------------
print("\n=== MODULE PATHS ===")

print(f"Module search paths:")
for path in sys.path[:5]:
    print(f"  {path}")

# COMMONLY USED STANDARD LIBRARY MODULES
# ---------------------------------------
print("\n=== USEFUL STANDARD MODULES ===")

# 1. pathlib - Object-oriented file paths
from pathlib import Path

current = Path('.')
print(f"\nCurrent path: {current.absolute()}")

# 2. urllib - URL handling
from urllib.parse import urlparse, urlencode

url = "https://example.com/page?name=Alice&age=25"
parsed = urlparse(url)
print(f"\nParsed URL: {parsed.netloc}{parsed.path}")

# 3. hashlib - Secure hashes
import hashlib

text = "Hello, World!"
hash_obj = hashlib.sha256(text.encode())
print(f"\nSHA256 hash: {hash_obj.hexdigest()[:16]}...")

# 4. pickle - Object serialization
import pickle

data = {"name": "Alice", "scores": [95, 87, 92]}
pickled = pickle.dumps(data)
unpickled = pickle.loads(pickled)
print(f"\nPickled and unpickled: {unpickled}")

# PRACTICAL EXAMPLES
# ------------------
print("\n=== PRACTICAL EXAMPLES ===")

# Example 1: Utility module
utility_module = '''
"""
Utility functions for common tasks
"""

import os
import json
from datetime import datetime

def save_json(data, filename):
    """Save data to JSON file"""
    with open(filename, 'w') as f:
        json.dump(data, f, indent=4)

def load_json(filename):
    """Load data from JSON file"""
    if not os.path.exists(filename):
        return None
    with open(filename, 'r') as f:
        return json.load(f)

def timestamp():
    """Get current timestamp"""
    return datetime.now().strftime("%Y%m%d_%H%M%S")

def ensure_dir(directory):
    """Create directory if it doesn't exist"""
    os.makedirs(directory, exist_ok=True)
'''

with open('utilities.py', 'w') as f:
    f.write(utility_module)

import utilities

test_data = {"message": "Hello", "count": 42}
utilities.save_json(test_data, "test_data.json")
loaded = utilities.load_json("test_data.json")
print(f"\nSaved and loaded: {loaded}")
print(f"Timestamp: {utilities.timestamp()}")

# CLEANUP
print("\n=== CLEANUP ===")

import shutil

# Remove created files and directories
files_to_remove = ['calculator.py', 'greetings.py', 'utilities.py', 'test_data.json']
for file in files_to_remove:
    if os.path.exists(file):
        os.remove(file)
        print(f"Removed {file}")

if os.path.exists('mypackage'):
    shutil.rmtree('mypackage')
    print("Removed mypackage directory")

# EXERCISES
# ----------
# 1. Create a module with functions for temperature conversion
# 2. Make a package for string utilities (capitalize, reverse, count, etc.)
# 3. Create a module that generates random passwords
# 4. Build a simple math library module with advanced functions
# 5. Create a module for file operations (read, write, copy, delete)
# 6. Make a package for data validation (email, phone, etc.)
# 7. Create a module with date/time utility functions
# 8. Build a configuration module that reads/writes settings
# 9. Create a logger module with different log levels
# 10. Make a package structure for a simple todo app

# Write your solutions below:
