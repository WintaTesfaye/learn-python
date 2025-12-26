# Lesson 13 Exercises: Exception Handling
# =========================================

"""
Complete these exercises after studying lesson13_exceptions.py
Practice error handling with try-except blocks.
"""

print("="*50)
print("LESSON 13 EXERCISES")
print("="*50)

# Exercise 1: Basic Try-Except
# ----------------------------
print("\n--- Exercise 1: Basic Try-Except ---")
# TODO: Try to divide 10 by 0
# TODO: Catch ZeroDivisionError
# TODO: Print error message




# Exercise 2: Multiple Exceptions
# -------------------------------
print("\n--- Exercise 2: Multiple Exceptions ---")
# TODO: Create function safe_divide(a, b)
# TODO: Catch ZeroDivisionError
# TODO: Catch TypeError (if inputs aren't numbers)
# TODO: Return result or None on error




# Exercise 3: Try-Except-Else
# ---------------------------
print("\n--- Exercise 3: Try-Except-Else ---")
# TODO: Try to convert "123" to int
# TODO: In else block, print "Conversion successful"
# TODO: Catch ValueError if conversion fails




# Exercise 4: Try-Except-Finally
# ------------------------------
print("\n--- Exercise 4: Try-Except-Finally ---")
# TODO: Try to open and read a file
# TODO: Catch FileNotFoundError
# TODO: In finally block, print "Operation completed"




# Exercise 5: Catching Multiple Types
# -----------------------------------
print("\n--- Exercise 5: Catching Multiple Types ---")
# TODO: Create function that accesses list index
# TODO: Catch (ValueError, IndexError, TypeError) in one except
# TODO: Print which error occurred




# Exercise 6: Getting Error Message
# ---------------------------------
print("\n--- Exercise 6: Getting Error Message ---")
# TODO: Try an operation that will fail
# TODO: Catch exception as 'e'
# TODO: Print error type and message




# Exercise 7: Raising Exceptions
# ------------------------------
print("\n--- Exercise 7: Raising Exceptions ---")
# TODO: Create function check_positive(num)
# TODO: Raise ValueError if num < 0
# TODO: Test with positive and negative numbers




# Exercise 8: Custom Exception
# ----------------------------
print("\n--- Exercise 8: Custom Exception ---")
# TODO: Create custom exception InsufficientFundsError
# TODO: Raise it in a withdraw function
# TODO: Catch and handle it




# Exercise 9: Input Validation
# ----------------------------
print("\n--- Exercise 9: Input Validation ---")
# TODO: Create function get_age()
# TODO: Try to convert input to int
# TODO: Catch ValueError
# TODO: Keep asking until valid




# Exercise 10: File Operation Safety
# ----------------------------------
print("\n--- Exercise 10: File Operation Safety ---")
# TODO: Create function safe_read_file(filename)
# TODO: Try to read file
# TODO: Catch FileNotFoundError
# TODO: Return content or None




# Exercise 11: List Access Safety
# -------------------------------
print("\n--- Exercise 11: List Access Safety ---")
# TODO: Create function safe_get(lst, index)
# TODO: Try to return lst[index]
# TODO: Catch IndexError
# TODO: Return None if error




# Exercise 12: Dictionary Access Safety
# -------------------------------------
print("\n--- Exercise 12: Dictionary Access Safety ---")
# TODO: Create function safe_dict_get(dict, key)
# TODO: Try to return dict[key]
# TODO: Catch KeyError
# TODO: Return default value




# Exercise 13: Type Checking
# --------------------------
print("\n--- Exercise 13: Type Checking ---")
# TODO: Create function add_numbers(a, b)
# TODO: Check if both are int or float
# TODO: Raise TypeError if not
# TODO: Test with various types




# Exercise 14: Re-raising Exception
# ---------------------------------
print("\n--- Exercise 14: Re-raising Exception ---")
# TODO: Create function that catches exception
# TODO: Log the error
# TODO: Re-raise using 'raise'




# Exercise 15: Assert Statement
# -----------------------------
print("\n--- Exercise 15: Assert Statement ---")
# TODO: Create function divide(a, b)
# TODO: Use assert b != 0
# TODO: Catch AssertionError




# Exercise 16: Calculator with Validation
# ---------------------------------------
print("\n--- Exercise 16: Calculator with Validation ---")
# TODO: Create calculator function
# TODO: Validate inputs are numbers
# TODO: Validate operation is valid (+, -, *, /)
# TODO: Handle division by zero
# TODO: Return result or error message




# Exercise 17: Age Validator
# --------------------------
print("\n--- Exercise 17: Age Validator ---")
# TODO: Create validate_age(age) function
# TODO: Raise ValueError if age < 0 or age > 150
# TODO: Test with valid and invalid ages




# Exercise 18: Email Validator
# ----------------------------
print("\n--- Exercise 18: Email Validator ---")
# TODO: Create validate_email(email) function
# TODO: Raise ValueError if no @ or no .
# TODO: Test with valid and invalid emails




# Exercise 19: Multiple Operations
# --------------------------------
print("\n--- Exercise 19: Multiple Operations ---")
# TODO: Create function that does:
#       1. Convert string to int
#       2. Access list at that index
#       3. Divide by another number
# TODO: Handle all possible exceptions




# Exercise 20: Context Manager Error
# ----------------------------------
print("\n--- Exercise 20: Context Manager Error ---")
# TODO: Use 'with' to open file
# TODO: Try to read it
# TODO: Catch exception inside with block




# BONUS Exercise 21: Retry Mechanism
# ----------------------------------
print("\n--- BONUS Exercise 21: Retry Mechanism ---")
# TODO: Create function retry_operation(func, max_attempts=3)
# TODO: Try to execute func
# TODO: Retry on exception up to max_attempts
# TODO: Raise exception if all attempts fail




# BONUS Exercise 22: Validation Decorator
# ---------------------------------------
print("\n--- BONUS Exercise 22: Validation Decorator ---")
# TODO: Create decorator @validate_positive
# TODO: Raises ValueError if argument is negative
# TODO: Apply to a function




# BONUS Exercise 23: Safe JSON Loader
# -----------------------------------
print("\n--- BONUS Exercise 23: Safe JSON Loader ---")
# TODO: Create function load_json_safe(filename)
# TODO: Handle FileNotFoundError
# TODO: Handle json.JSONDecodeError
# TODO: Return dict or empty dict on error




print("\n" + "="*50)
print("Superb! Continue to lesson14_modules.py")
print("="*50)
