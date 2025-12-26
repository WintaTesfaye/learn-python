# Lesson 15 Exercises: Advanced Topics
# ======================================

"""
Complete these exercises after studying lesson15_advanced_topics.py
Practice decorators, generators, comprehensions, and advanced concepts.
"""

print("="*50)
print("LESSON 15 EXERCISES")
print("="*50)

# Exercise 1: Simple Decorator
# ----------------------------
print("\n--- Exercise 1: Simple Decorator ---")
# TODO: Create decorator @uppercase_result
# TODO: Converts function return value to uppercase
# TODO: Apply to function that returns a string




# Exercise 2: Timing Decorator
# ----------------------------
print("\n--- Exercise 2: Timing Decorator ---")
# TODO: Create @timer decorator
# TODO: Measures function execution time
# TODO: Prints time taken
# TODO: Test with a function




# Exercise 3: Logging Decorator
# -----------------------------
print("\n--- Exercise 3: Logging Decorator ---")
# TODO: Create @log_call decorator
# TODO: Prints "Calling [function_name]"
# TODO: Prints arguments
# TODO: Test with function




# Exercise 4: Basic Generator
# ---------------------------
print("\n--- Exercise 4: Basic Generator ---")
# TODO: Create generator count_up_to(n)
# TODO: Yields numbers from 1 to n
# TODO: Use yield statement




# Exercise 5: Fibonacci Generator
# -------------------------------
print("\n--- Exercise 5: Fibonacci Generator ---")
# TODO: Create generator fibonacci(n)
# TODO: Yields first n Fibonacci numbers
# TODO: Use yield




# Exercise 6: Generator Expression
# --------------------------------
print("\n--- Exercise 6: Generator Expression ---")
# TODO: Create generator for squares of 1-10
# TODO: Use () not []
# TODO: Print first 5 values




# Exercise 7: Map Function
# ------------------------
print("\n--- Exercise 7: Map Function ---")
# TODO: Use map to square all numbers in list
# TODO: Use map to convert strings to uppercase
# TODO: Convert results to list




# Exercise 8: Filter Function
# ---------------------------
print("\n--- Exercise 8: Filter Function ---")
# TODO: Use filter to get even numbers from list
# TODO: Use filter to get strings longer than 5 chars
# TODO: Convert results to list




# Exercise 9: Reduce Function
# ---------------------------
print("\n--- Exercise 9: Reduce Function ---")
# TODO: Import reduce from functools
# TODO: Use reduce to find product of numbers
# TODO: Use reduce to find maximum




# Exercise 10: List Comprehension Advanced
# ----------------------------------------
print("\n--- Exercise 10: List Comprehension Advanced ---")
# TODO: Create nested list comprehension for matrix
# TODO: Flatten 2D list using comprehension
# TODO: Create list of tuples (number, square)




# Exercise 11: Dictionary Comprehension Advanced
# ----------------------------------------------
print("\n--- Exercise 11: Dictionary Comprehension Advanced ---")
# TODO: Create dict {word: len(word)} from list
# TODO: Create dict with conditional (only even values)
# TODO: Invert dictionary (swap keys and values)




# Exercise 12: Set Comprehension
# ------------------------------
print("\n--- Exercise 12: Set Comprehension ---")
# TODO: Create set of squares for 1-10
# TODO: Create set of unique lengths from word list
# TODO: Create set with condition




# Exercise 13: Lambda Functions
# -----------------------------
print("\n--- Exercise 13: Lambda Functions ---")
# TODO: Create lambda to calculate area of rectangle
# TODO: Sort list of tuples by second element using lambda
# TODO: Filter using lambda




# Exercise 14: Decorator with Parameters
# --------------------------------------
print("\n--- Exercise 14: Decorator with Parameters ---")
# TODO: Create @repeat(n) decorator
# TODO: Executes function n times
# TODO: Test with different n values




# Exercise 15: Context Manager
# ----------------------------
print("\n--- Exercise 15: Context Manager ---")
# TODO: Create context manager using @contextmanager
# TODO: Prints "Starting" and "Ending"
# TODO: Use with statement to test




# Exercise 16: Regular Expression - Email
# ---------------------------------------
print("\n--- Exercise 16: Regular Expression - Email ---")
# TODO: Import re
# TODO: Create pattern for email validation
# TODO: Test with valid and invalid emails




# Exercise 17: Regular Expression - Phone
# ---------------------------------------
print("\n--- Exercise 17: Regular Expression - Phone ---")
# TODO: Find all phone numbers in text
# TODO: Pattern: (XXX) XXX-XXXX or XXX-XXX-XXXX
# TODO: Extract and print




# Exercise 18: Type Hints
# -----------------------
print("\n--- Exercise 18: Type Hints ---")
# TODO: Create function with type hints
# TODO: Hint parameters and return type
# TODO: Example: def greet(name: str) -> str:




# Exercise 19: Multiple Decorators
# --------------------------------
print("\n--- Exercise 19: Multiple Decorators ---")
# TODO: Create two decorators @bold and @italic
# TODO: Apply both to a function
# TODO: Demonstrate stacking




# Exercise 20: Generator Pipeline
# -------------------------------
print("\n--- Exercise 20: Generator Pipeline ---")
# TODO: Create generator that yields numbers
# TODO: Create generator that squares them
# TODO: Chain generators together




# Exercise 21: Memoization Decorator
# ----------------------------------
print("\n--- Exercise 21: Memoization Decorator ---")
# TODO: Create @memoize decorator
# TODO: Caches function results
# TODO: Test with fibonacci function




# Exercise 22: All/Any Functions
# ------------------------------
print("\n--- Exercise 22: All/Any Functions ---")
# TODO: Use all() to check if all numbers are positive
# TODO: Use any() to check if any number is even
# TODO: Test with various lists




# Exercise 23: Zip and Enumerate Together
# ---------------------------------------
print("\n--- Exercise 23: Zip and Enumerate Together ---")
# TODO: Use enumerate and zip together
# TODO: Print index, name, and score
# TODO: From two lists




# BONUS Exercise 24: Class Decorator
# ----------------------------------
print("\n--- BONUS Exercise 24: Class Decorator ---")
# TODO: Create decorator that adds method to class
# TODO: Or modifies existing method
# TODO: Apply to a class




# BONUS Exercise 25: Generator with Context Manager
# -------------------------------------------------
print("\n--- BONUS Exercise 25: Generator with Context Manager ---")
# TODO: Create context manager using generator
# TODO: Handles file operations
# TODO: Use @contextmanager




# BONUS Exercise 26: Advanced Comprehension
# -----------------------------------------
print("\n--- BONUS Exercise 26: Advanced Comprehension ---")
# TODO: Flatten nested list of lists
# TODO: Create matrix transpose using comprehension
# TODO: Filter and transform in one comprehension




# BONUS Exercise 27: Function Pipeline
# ------------------------------------
print("\n--- BONUS Exercise 27: Function Pipeline ---")
# TODO: Create compose function
# TODO: Chains multiple functions together
# TODO: Example: compose(f, g, h)(x) = f(g(h(x)))




print("\n" + "="*50)
print("CONGRATULATIONS!")
print("You've completed all 15 lessons and exercises!")
print("You're now ready to build amazing Python projects!")
print("="*50)
print("\nNext Steps:")
print("1. Review any topics you found challenging")
print("2. Build projects from project_ideas.py")
print("3. Contribute to open-source Python projects")
print("4. Keep coding and learning!")
print("="*50)
