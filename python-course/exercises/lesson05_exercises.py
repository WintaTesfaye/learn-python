# Lesson 5 Exercises: User Input and Conditionals
# ================================================

"""
Complete these exercises after studying lesson05_input_conditionals.py
Practice if/elif/else statements and user input handling.
"""

print("="*50)
print("LESSON 5 EXERCISES")
print("="*50)

# NOTE: For exercises requiring input(), uncomment the lines when testing
# The exercises are set up with default values for quick testing

# Exercise 1: Simple If Statement
# -------------------------------
print("\n--- Exercise 1: Simple If Statement ---")
# TODO: Create age = 20
# TODO: If age >= 18, print "You are an adult"




# Exercise 2: If-Else Statement
# -----------------------------
print("\n--- Exercise 2: If-Else Statement ---")
# TODO: Create temperature = 75
# TODO: If temp > 70, print "It's warm"
# TODO: Else print "It's cool"




# Exercise 3: If-Elif-Else Chain
# ------------------------------
print("\n--- Exercise 3: If-Elif-Else Chain ---")
# TODO: Create score = 85
# TODO: Print grade based on score:
#       90+ = "A", 80-89 = "B", 70-79 = "C", 60-69 = "D", below 60 = "F"




# Exercise 4: Multiple Conditions (AND)
# -------------------------------------
print("\n--- Exercise 4: Multiple Conditions (AND) ---")
# TODO: Create age = 25, has_license = True
# TODO: If age >= 18 AND has_license, print "You can drive"
# TODO: Else print "You cannot drive"




# Exercise 5: Multiple Conditions (OR)
# ------------------------------------
print("\n--- Exercise 5: Multiple Conditions (OR) ---")
# TODO: Create day = "Saturday"
# TODO: If day is "Saturday" OR "Sunday", print "It's the weekend!"
# TODO: Else print "It's a weekday"




# Exercise 6: Nested If Statements
# --------------------------------
print("\n--- Exercise 6: Nested If Statements ---")
# TODO: Create age = 16, has_permission = True
# TODO: If age >= 13:
#           If has_permission:
#               print "You can join"
#           Else:
#               print "You need permission"
#       Else:
#           print "Too young"




# Exercise 7: Number Comparison
# -----------------------------
print("\n--- Exercise 7: Number Comparison ---")
# TODO: Create num = 0
# TODO: Check if positive, negative, or zero




# Exercise 8: Even or Odd
# -----------------------
print("\n--- Exercise 8: Even or Odd ---")
# TODO: Create number = 17
# TODO: Use modulus to check if even or odd
# TODO: Print the result




# Exercise 9: Range Checker
# -------------------------
print("\n--- Exercise 9: Range Checker ---")
# TODO: Create number = 45
# TODO: Check if number is between 1 and 100 (inclusive)




# Exercise 10: Ternary Operator
# -----------------------------
print("\n--- Exercise 10: Ternary Operator ---")
# TODO: Create age = 20
# TODO: Use ternary: status = "Adult" if age >= 18 else "Minor"
# TODO: Print status




# Exercise 11: Grade Calculator
# -----------------------------
print("\n--- Exercise 11: Grade Calculator ---")
# TODO: Create three test scores
# TODO: Calculate average
# TODO: Determine letter grade
# TODO: Print result




# Exercise 12: Leap Year Checker
# ------------------------------
print("\n--- Exercise 12: Leap Year Checker ---")
# TODO: Create year = 2024
# TODO: A leap year is:
#       - Divisible by 4
#       - NOT divisible by 100 (unless also divisible by 400)
# TODO: Print if leap year or not




# Exercise 13: BMI Calculator with Categories
# -------------------------------------------
print("\n--- Exercise 13: BMI Calculator with Categories ---")
# TODO: Create weight = 70 (kg), height = 1.75 (meters)
# TODO: Calculate BMI = weight / (height ** 2)
# TODO: Categories:
#       < 18.5: Underweight
#       18.5-24.9: Normal
#       25-29.9: Overweight
#       >= 30: Obese




# Exercise 14: Triangle Type
# --------------------------
print("\n--- Exercise 14: Triangle Type ---")
# TODO: Create side1 = 5, side2 = 5, side3 = 8
# TODO: Determine if:
#       - All equal: Equilateral
#       - Two equal: Isosceles
#       - All different: Scalene




# Exercise 15: Discount Calculator
# --------------------------------
print("\n--- Exercise 15: Discount Calculator ---")
# TODO: Create purchase_amount = 150
# TODO: Discounts:
#       < $50: 0%
#       $50-$100: 10%
#       $100-$200: 15%
#       > $200: 20%
# TODO: Calculate and print final price




# Exercise 16: Password Validator
# -------------------------------
print("\n--- Exercise 16: Password Validator ---")
# TODO: Create password = "Pass123"
# TODO: Check:
#       - Length at least 8
#       - Has uppercase letter
#       - Has digit
# TODO: Print "Valid" or specific error messages




# Exercise 17: Ticket Pricing
# ---------------------------
print("\n--- Exercise 17: Ticket Pricing ---")
# TODO: Create age = 25, is_student = False
# TODO: Prices:
#       Child (< 12): $5
#       Student: $8
#       Adult: $12
#       Senior (65+): $7
# TODO: Calculate and print ticket price




# Exercise 18: Tax Bracket
# ------------------------
print("\n--- Exercise 18: Tax Bracket ---")
# TODO: Create income = 50000
# TODO: Tax rates:
#       0-20000: 0%
#       20001-40000: 10%
#       40001-80000: 20%
#       80001+: 30%
# TODO: Calculate and print tax amount




# Exercise 19: User Input - Age Checker
# -------------------------------------
print("\n--- Exercise 19: User Input - Age Checker ---")
# TODO: Uncomment to test with actual input
# age = int(input("Enter your age: "))
age = 21  # Default for testing
# TODO: Print different messages based on age ranges:
#       0-12: Child, 13-19: Teenager, 20-59: Adult, 60+: Senior




# Exercise 20: User Input - Simple Calculator
# -------------------------------------------
print("\n--- Exercise 20: User Input - Simple Calculator ---")
# TODO: Uncomment to test with actual input
# num1 = float(input("Enter first number: "))
# num2 = float(input("Enter second number: "))
# operation = input("Enter operation (+, -, *, /): ")

num1 = 10  # Default for testing
num2 = 5
operation = "+"

# TODO: Use if/elif to perform the operation
# TODO: Handle division by zero




# BONUS Exercise 21: Rock, Paper, Scissors (Setup)
# ------------------------------------------------
print("\n--- BONUS Exercise 21: Rock, Paper, Scissors ---")
# TODO: Create player = "rock", computer = "scissors"
# TODO: Determine winner using if/elif
# TODO: Rock beats Scissors
#       Scissors beats Paper
#       Paper beats Rock




# BONUS Exercise 22: Shipping Cost Calculator
# -------------------------------------------
print("\n--- BONUS Exercise 22: Shipping Cost Calculator ---")
# TODO: Create weight = 5.5, distance = 150
# TODO: Base cost = $5
# TODO: Add $0.50 per kg over 5kg
# TODO: Add $0.10 per mile over 100 miles
# TODO: Calculate and print total shipping cost




# BONUS Exercise 23: Login System
# -------------------------------
print("\n--- BONUS Exercise 23: Login System ---")
# TODO: Create correct_user = "admin", correct_pass = "python123"
# TODO: Create user_input = "admin", pass_input = "python123"
# TODO: Check if both match
# TODO: Print "Login successful" or "Invalid credentials"




print("\n" + "="*50)
print("Excellent progress! You've completed the beginner section!")
print("Move on to lesson06_lists.py (Intermediate Level)")
print("="*50)
