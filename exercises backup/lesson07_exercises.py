# Lesson 7 Exercises: Tuples and Sets
# =====================================

"""
Complete these exercises after studying lesson07_tuples_sets.py
Practice working with tuples (immutable) and sets (unique collections).
"""

print("="*50)
print("LESSON 7 EXERCISES")
print("="*50)

# Exercise 1: Creating Tuples
# ---------------------------
print("\n--- Exercise 1: Creating Tuples ---")
# TODO: Create a tuple of 5 colors
# TODO: Create a tuple with one element (remember the comma!)
# TODO: Create a tuple of mixed data types




# Exercise 2: Accessing Tuple Elements
# ------------------------------------
print("\n--- Exercise 2: Accessing Tuple Elements ---")
# TODO: Create coordinates = (10, 20, 30)
# TODO: Access and print each element
# TODO: Access using negative indexing




# Exercise 3: Tuple Slicing
# -------------------------
print("\n--- Exercise 3: Tuple Slicing ---")
# TODO: Create numbers = (0, 1, 2, 3, 4, 5, 6, 7, 8, 9)
# TODO: Get first 5 elements
# TODO: Get last 3 elements
# TODO: Get every 2nd element




# Exercise 4: Tuple Operations
# ----------------------------
print("\n--- Exercise 4: Tuple Operations ---")
# TODO: Create tuple1 = (1, 2, 3) and tuple2 = (4, 5, 6)
# TODO: Concatenate them
# TODO: Repeat tuple1 three times
# TODO: Find length




# Exercise 5: Tuple Methods
# -------------------------
print("\n--- Exercise 5: Tuple Methods ---")
# TODO: Create numbers = (1, 2, 3, 2, 4, 2, 5)
# TODO: Count occurrences of 2
# TODO: Find index of first 3




# Exercise 6: Tuple Unpacking
# ---------------------------
print("\n--- Exercise 6: Tuple Unpacking ---")
# TODO: Create person = ("Alice", 25, "Engineer")
# TODO: Unpack into name, age, job variables
# TODO: Print each variable




# Exercise 7: Swapping with Tuples
# --------------------------------
print("\n--- Exercise 7: Swapping with Tuples ---")
# TODO: Create a = 10, b = 20
# TODO: Swap values using tuple unpacking
# TODO: Print before and after




# Exercise 8: Multiple Return Values
# ----------------------------------
print("\n--- Exercise 8: Multiple Return Values ---")
# TODO: Create a function that returns (min, max, avg) of a list
# TODO: Test with numbers = [5, 2, 8, 1, 9]
# TODO: Unpack the returned tuple




# Exercise 9: Creating Sets
# -------------------------
print("\n--- Exercise 9: Creating Sets ---")
# TODO: Create a set of 5 fruits
# TODO: Create a set with duplicate values and observe
# TODO: Create a set from a list




# Exercise 10: Set Operations - Union
# -----------------------------------
print("\n--- Exercise 10: Set Operations - Union ---")
# TODO: Create set_a = {1, 2, 3, 4}
# TODO: Create set_b = {3, 4, 5, 6}
# TODO: Find union (all elements from both)




# Exercise 11: Set Operations - Intersection
# ------------------------------------------
print("\n--- Exercise 11: Set Operations - Intersection ---")
# TODO: Use sets from Exercise 10
# TODO: Find intersection (common elements)




# Exercise 12: Set Operations - Difference
# ----------------------------------------
print("\n--- Exercise 12: Set Operations - Difference ---")
# TODO: Use sets from Exercise 10
# TODO: Find set_a - set_b
# TODO: Find set_b - set_a




# Exercise 13: Set Operations - Symmetric Difference
# --------------------------------------------------
print("\n--- Exercise 13: Set Operations - Symmetric Difference ---")
# TODO: Use sets from Exercise 10
# TODO: Find symmetric difference (in either, but not both)




# Exercise 14: Adding to Sets
# ---------------------------
print("\n--- Exercise 14: Adding to Sets ---")
# TODO: Create colors = {"red", "green", "blue"}
# TODO: Add "yellow" using add()
# TODO: Add multiple colors using update()




# Exercise 15: Removing from Sets
# -------------------------------
print("\n--- Exercise 15: Removing from Sets ---")
# TODO: Create numbers = {1, 2, 3, 4, 5}
# TODO: Remove 3 using remove()
# TODO: Discard 10 (won't error if not found)
# TODO: Pop a random element




# Exercise 16: Set Membership
# ---------------------------
print("\n--- Exercise 16: Set Membership ---")
# TODO: Create fruits = {"apple", "banana", "cherry"}
# TODO: Check if "banana" is in set
# TODO: Check if "grape" is not in set




# Exercise 17: Subset and Superset
# --------------------------------
print("\n--- Exercise 17: Subset and Superset ---")
# TODO: Create set_a = {1, 2, 3}
# TODO: Create set_b = {1, 2, 3, 4, 5}
# TODO: Check if set_a is subset of set_b
# TODO: Check if set_b is superset of set_a




# Exercise 18: Disjoint Sets
# --------------------------
print("\n--- Exercise 18: Disjoint Sets ---")
# TODO: Create set_a = {1, 2, 3}
# TODO: Create set_b = {4, 5, 6}
# TODO: Check if they're disjoint (no common elements)




# Exercise 19: Remove Duplicates from List
# ----------------------------------------
print("\n--- Exercise 19: Remove Duplicates from List ---")
# TODO: Create numbers = [1, 2, 2, 3, 4, 4, 5, 1, 2]
# TODO: Convert to set and back to list
# TODO: Print unique values




# Exercise 20: Common Elements
# ----------------------------
print("\n--- Exercise 20: Common Elements ---")
# TODO: Create list1 = ["apple", "banana", "cherry"]
# TODO: Create list2 = ["cherry", "date", "apple", "fig"]
# TODO: Find common elements using sets




# Exercise 21: Set Comprehension
# ------------------------------
print("\n--- Exercise 21: Set Comprehension ---")
# TODO: Create a set of squares for 1-10
# TODO: Create a set of even numbers from 1-20




# Exercise 22: Frozen Sets
# ------------------------
print("\n--- Exercise 22: Frozen Sets ---")
# TODO: Create a frozenset from [1, 2, 3, 4]
# TODO: Try to use it as a dictionary key
# TODO: Demonstrate it's immutable




# Exercise 23: Unique Characters
# ------------------------------
print("\n--- Exercise 23: Unique Characters ---")
# TODO: Create text = "hello world"
# TODO: Find all unique characters using set
# TODO: Count unique characters




# BONUS Exercise 24: Student Attendance
# -------------------------------------
print("\n--- BONUS Exercise 24: Student Attendance ---")
# TODO: Create monday = {"Alice", "Bob", "Charlie", "David"}
# TODO: Create tuesday = {"Bob", "Charlie", "Eve", "Frank"}
# TODO: Find students present both days
# TODO: Find students only on Monday
# TODO: Find all unique students




# BONUS Exercise 25: Tuple as Dictionary Key
# ------------------------------------------
print("\n--- BONUS Exercise 25: Tuple as Dictionary Key ---")
# TODO: Create a dictionary with tuple keys
# TODO: Keys: coordinate tuples like (0,0), (1,2), (3,4)
# TODO: Values: location names
# TODO: Access a value using tuple key




# BONUS Exercise 26: Set Operations Combined
# ------------------------------------------
print("\n--- BONUS Exercise 26: Set Operations Combined ---")
# TODO: Create three sets of students in different clubs
# TODO: club_math = {"Alice", "Bob", "Charlie"}
# TODO: club_science = {"Bob", "David", "Eve"}
# TODO: club_art = {"Charlie", "Eve", "Frank"}
# TODO: Find students in all three clubs
# TODO: Find students in at least two clubs




print("\n" + "="*50)
print("Excellent! Move on to lesson08_dictionaries.py")
print("="*50)
