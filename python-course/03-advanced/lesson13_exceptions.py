"""
LESSON 13: Exception Handling and Error Management
===================================================
Handle errors gracefully to make your programs more robust.
"""

# BASIC TRY-EXCEPT
# ----------------
print("=== BASIC TRY-EXCEPT ===")

# Without exception handling
# result = 10 / 0  # This would crash the program

# With exception handling
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Error: Cannot divide by zero!")
    result = None

print(f"Result: {result}")

# CATCHING DIFFERENT EXCEPTIONS
# ------------------------------
print("\n=== MULTIPLE EXCEPTIONS ===")

def divide_numbers(a, b):
    try:
        result = a / b
        print(f"{a} / {b} = {result}")
    except ZeroDivisionError:
        print("Error: Cannot divide by zero")
    except TypeError:
        print("Error: Please provide numbers")

divide_numbers(10, 2)
divide_numbers(10, 0)
divide_numbers(10, "two")

# CATCHING MULTIPLE EXCEPTIONS AT ONCE
# -------------------------------------
print("\n=== CATCHING MULTIPLE ===")

def process_input(value):
    try:
        number = int(value)
        result = 100 / number
        print(f"Result: {result}")
    except (ValueError, ZeroDivisionError) as e:
        print(f"Error occurred: {e}")

process_input("5")
process_input("0")
process_input("abc")

# GETTING EXCEPTION INFORMATION
# ------------------------------
print("\n=== EXCEPTION INFORMATION ===")

try:
    numbers = [1, 2, 3]
    print(numbers[10])
except IndexError as e:
    print(f"Error type: {type(e).__name__}")
    print(f"Error message: {e}")
    print(f"Error args: {e.args}")

# ELSE CLAUSE
# -----------
print("\n=== ELSE CLAUSE ===")

# else runs if no exception occurred
def divide_with_else(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("Cannot divide by zero")
    else:
        print(f"Division successful: {result}")
        return result

divide_with_else(10, 2)
divide_with_else(10, 0)

# FINALLY CLAUSE
# --------------
print("\n=== FINALLY CLAUSE ===")

# finally always runs, regardless of exceptions
def open_file_safely(filename):
    file = None
    try:
        file = open(filename, 'r')
        content = file.read()
        print(f"File content: {content[:50]}...")
    except FileNotFoundError:
        print(f"File {filename} not found")
    finally:
        print("Cleanup: Closing file if open")
        if file:
            file.close()

# Create test file
with open('test.txt', 'w') as f:
    f.write("This is a test file with some content.")

open_file_safely('test.txt')
open_file_safely('nonexistent.txt')

# RAISING EXCEPTIONS
# ------------------
print("\n=== RAISING EXCEPTIONS ===")

def validate_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative")
    elif age > 150:
        raise ValueError("Age seems unrealistic")
    else:
        print(f"Age {age} is valid")

validate_age(25)

try:
    validate_age(-5)
except ValueError as e:
    print(f"Validation error: {e}")

try:
    validate_age(200)
except ValueError as e:
    print(f"Validation error: {e}")

# RE-RAISING EXCEPTIONS
# ---------------------
print("\n=== RE-RAISING EXCEPTIONS ===")

def process_data(data):
    try:
        # Some processing
        result = int(data)
        return result
    except ValueError:
        print("Logging: Invalid data format")
        raise  # Re-raise the exception

try:
    process_data("abc")
except ValueError:
    print("Caught re-raised exception")

# CUSTOM EXCEPTIONS
# -----------------
print("\n=== CUSTOM EXCEPTIONS ===")

# Define custom exception classes
class InsufficientFundsError(Exception):
    """Raised when account has insufficient funds"""
    pass

class InvalidAccountError(Exception):
    """Raised when account number is invalid"""
    def __init__(self, account_number, message="Invalid account"):
        self.account_number = account_number
        self.message = message
        super().__init__(self.message)

class BankAccount:
    def __init__(self, account_number, balance=0):
        self.account_number = account_number
        self.balance = balance
    
    def withdraw(self, amount):
        if amount > self.balance:
            raise InsufficientFundsError(
                f"Cannot withdraw ${amount}. Balance: ${self.balance}"
            )
        self.balance -= amount
        print(f"Withdrew ${amount}. New balance: ${self.balance}")

account = BankAccount("12345", 100)

try:
    account.withdraw(50)
    account.withdraw(100)  # This will fail
except InsufficientFundsError as e:
    print(f"Transaction failed: {e}")

# EXCEPTION HIERARCHY
# -------------------
print("\n=== EXCEPTION HIERARCHY ===")

# Catching base exception catches derived exceptions
def handle_exceptions(value):
    try:
        result = 10 / int(value)
        print(f"Result: {result}")
    except ArithmeticError:  # Catches ZeroDivisionError (derived class)
        print("Arithmetic error occurred")
    except ValueError:
        print("Invalid value")

handle_exceptions("0")
handle_exceptions("abc")

# COMMON EXCEPTIONS
# -----------------
print("\n=== COMMON EXCEPTIONS ===")

# ValueError
try:
    int("abc")
except ValueError:
    print("ValueError: Invalid literal for int()")

# TypeError
try:
    "2" + 2
except TypeError:
    print("TypeError: Cannot concatenate str and int")

# IndexError
try:
    list_items = [1, 2, 3]
    print(list_items[10])
except IndexError:
    print("IndexError: List index out of range")

# KeyError
try:
    dict_items = {"a": 1, "b": 2}
    print(dict_items["c"])
except KeyError:
    print("KeyError: Key not found in dictionary")

# AttributeError
try:
    number = 42
    number.append(5)
except AttributeError:
    print("AttributeError: Object has no such attribute")

# FileNotFoundError
try:
    open("nonexistent_file.txt", "r")
except FileNotFoundError:
    print("FileNotFoundError: File does not exist")

# CONTEXT MANAGERS WITH EXCEPTIONS
# ---------------------------------
print("\n=== CONTEXT MANAGERS ===")

# Context managers handle cleanup automatically
class DatabaseConnection:
    def __init__(self, db_name):
        self.db_name = db_name
        self.connected = False
    
    def __enter__(self):
        print(f"Connecting to {self.db_name}")
        self.connected = True
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        print(f"Closing connection to {self.db_name}")
        self.connected = False
        if exc_type:
            print(f"Exception occurred: {exc_type.__name__}")
        return False  # Propagate exception

try:
    with DatabaseConnection("mydb") as db:
        print("Working with database")
        raise ValueError("Something went wrong")
except ValueError as e:
    print(f"Caught: {e}")

# ASSERTION ERRORS
# ----------------
print("\n=== ASSERTIONS ===")

def calculate_average(numbers):
    assert len(numbers) > 0, "List cannot be empty"
    return sum(numbers) / len(numbers)

print(f"Average: {calculate_average([1, 2, 3, 4, 5])}")

try:
    calculate_average([])
except AssertionError as e:
    print(f"Assertion failed: {e}")

# LOGGING EXCEPTIONS
# ------------------
print("\n=== LOGGING EXCEPTIONS ===")

import traceback

def risky_function():
    try:
        result = 10 / 0
    except Exception as e:
        print("Error occurred:")
        print(traceback.format_exc())

risky_function()

# BEST PRACTICES
# --------------
print("\n=== BEST PRACTICES ===")

# 1. Be specific with exceptions
def good_exception_handling(value):
    try:
        result = int(value) / 10
        return result
    except ValueError:
        print("Invalid integer format")
    except ZeroDivisionError:
        print("Cannot divide by zero")
    except Exception as e:
        print(f"Unexpected error: {e}")

# 2. Don't catch exceptions you can't handle
# Bad: except Exception: pass
# Good: Only catch what you expect

# 3. Clean up resources in finally
def process_file(filename):
    file = None
    try:
        file = open(filename, 'r')
        # Process file
    except FileNotFoundError:
        print(f"File {filename} not found")
    finally:
        if file:
            file.close()

# PRACTICAL EXAMPLES
# ------------------
print("\n=== PRACTICAL EXAMPLES ===")

# Example 1: Safe input validation
def get_positive_integer(prompt):
    while True:
        try:
            value = int(input(prompt) if False else "10")  # Demo mode
            if value <= 0:
                raise ValueError("Number must be positive")
            return value
        except ValueError as e:
            print(f"Invalid input: {e}. Try again.")
            return 10  # Default for demo

number = get_positive_integer("Enter a positive number: ")
print(f"You entered: {number}")

# Example 2: Safe dictionary access
def safe_dict_get(dictionary, key, default=None):
    try:
        return dictionary[key]
    except KeyError:
        return default

data = {"name": "Alice", "age": 25}
print(f"Name: {safe_dict_get(data, 'name')}")
print(f"City: {safe_dict_get(data, 'city', 'Unknown')}")

# Example 3: Retry mechanism
def retry_operation(func, max_attempts=3):
    for attempt in range(max_attempts):
        try:
            return func()
        except Exception as e:
            print(f"Attempt {attempt + 1} failed: {e}")
            if attempt == max_attempts - 1:
                print("Max attempts reached")
                raise

# Example 4: Validation decorator
def validate_positive(func):
    def wrapper(number):
        if number <= 0:
            raise ValueError("Number must be positive")
        return func(number)
    return wrapper

@validate_positive
def calculate_square_root(number):
    return number ** 0.5

try:
    print(f"Square root of 16: {calculate_square_root(16)}")
    print(f"Square root of -4: {calculate_square_root(-4)}")
except ValueError as e:
    print(f"Error: {e}")

# CLEANUP
import os
if os.path.exists('test.txt'):
    os.remove('test.txt')
    print("\nCleaned up test files")

# EXERCISES
# ----------
# 1. Write a function that safely converts a string to integer with error handling
# 2. Create a calculator that handles division by zero and invalid inputs
# 3. Write a file reader that handles missing files gracefully
# 4. Create a custom exception for invalid email addresses
# 5. Implement a function that retries an operation up to 3 times
# 6. Create a password validator with custom exceptions
# 7. Write a function to safely access nested dictionary values
# 8. Implement error handling for a user registration system
# 9. Create a context manager for timing code execution
# 10. Build a robust input system that keeps asking until valid input is provided

# Write your solutions below:
