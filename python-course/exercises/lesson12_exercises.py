# Lesson 12 Exercises: File Handling
# ====================================

"""
Complete these exercises after studying lesson12_file_handling.py
Practice reading, writing, and manipulating files.
"""

print("="*50)
print("LESSON 12 EXERCISES")
print("="*50)

# Exercise 1: Writing to File
# ---------------------------
print("\n--- Exercise 1: Writing to File ---")
# TODO: Create and write 3 lines to 'myfile.txt'
# TODO: Use 'w' mode
# TODO: Close the file properly




# Exercise 2: Reading from File
# -----------------------------
print("\n--- Exercise 2: Reading from File ---")
# TODO: Read the file you created in Exercise 1
# TODO: Print the contents
# TODO: Use with statement




# Exercise 3: Appending to File
# -----------------------------
print("\n--- Exercise 3: Appending to File ---")
# TODO: Append 2 more lines to 'myfile.txt'
# TODO: Read and print entire file




# Exercise 4: Reading Lines
# -------------------------
print("\n--- Exercise 4: Reading Lines ---")
# TODO: Create file with 5 lines
# TODO: Read it line by line
# TODO: Print with line numbers




# Exercise 5: File Existence Check
# --------------------------------
print("\n--- Exercise 5: File Existence Check ---")
# TODO: Check if 'myfile.txt' exists
# TODO: Check if 'nonexistent.txt' exists
# TODO: Use os.path.exists()




# Exercise 6: Copying File
# ------------------------
print("\n--- Exercise 6: Copying File ---")
# TODO: Read from 'myfile.txt'
# TODO: Write contents to 'copy.txt'
# TODO: Use with statements for both




# Exercise 7: Counting Words
# --------------------------
print("\n--- Exercise 7: Counting Words ---")
# TODO: Create a text file with a sentence
# TODO: Count total words in file
# TODO: Print the count




# Exercise 8: Counting Lines
# --------------------------
print("\n--- Exercise 8: Counting Lines ---")
# TODO: Count number of lines in a file
# TODO: Don't use len(readlines())
# TODO: Use a loop




# Exercise 9: Find and Replace
# ----------------------------
print("\n--- Exercise 9: Find and Replace ---")
# TODO: Create file with text containing "Python"
# TODO: Replace "Python" with "Java"
# TODO: Write back to file




# Exercise 10: CSV Writing
# ------------------------
print("\n--- Exercise 10: CSV Writing ---")
# TODO: Create CSV file with student data
# TODO: Columns: Name, Age, Grade
# TODO: Add 3 students
# TODO: Use csv module




# Exercise 11: CSV Reading
# ------------------------
print("\n--- Exercise 11: CSV Reading ---")
# TODO: Read the CSV file from Exercise 10
# TODO: Print each row
# TODO: Use csv.reader()




# Exercise 12: JSON Writing
# -------------------------
print("\n--- Exercise 12: JSON Writing ---")
# TODO: Create a dictionary with person info
# TODO: Write to 'person.json'
# TODO: Use json.dump() with indent




# Exercise 13: JSON Reading
# -------------------------
print("\n--- Exercise 13: JSON Reading ---")
# TODO: Read 'person.json'
# TODO: Print the data
# TODO: Access specific values




# Exercise 14: File Statistics
# ----------------------------
print("\n--- Exercise 14: File Statistics ---")
# TODO: Create function that returns:
#       - Number of lines
#       - Number of words
#       - Number of characters
# TODO: Test with a file




# Exercise 15: Longest Line
# -------------------------
print("\n--- Exercise 15: Longest Line ---")
# TODO: Find the longest line in a file
# TODO: Print the line and its length




# Exercise 16: Directory Listing
# ------------------------------
print("\n--- Exercise 16: Directory Listing ---")
# TODO: List all .txt files in current directory
# TODO: Use os.listdir()




# Exercise 17: Log File Writer
# ----------------------------
print("\n--- Exercise 17: Log File Writer ---")
# TODO: Create function write_log(message)
# TODO: Append message with timestamp to log.txt
# TODO: Format: [YYYY-MM-DD HH:MM:SS] message




# Exercise 18: Contact Book File
# ------------------------------
print("\n--- Exercise 18: Contact Book File ---")
# TODO: Create contacts dictionary
# TODO: Save to JSON file
# TODO: Load from JSON file
# TODO: Add new contact and save




# Exercise 19: Todo List File
# ---------------------------
print("\n--- Exercise 19: Todo List File ---")
# TODO: Create list of tasks
# TODO: Save to file (one per line)
# TODO: Load tasks from file
# TODO: Add new task and save




# Exercise 20: Binary File
# ------------------------
print("\n--- Exercise 20: Binary File ---")
# TODO: Write bytes to a binary file
# TODO: Read the binary file
# TODO: Print the bytes




# BONUS Exercise 21: File Search
# ------------------------------
print("\n--- BONUS Exercise 21: File Search ---")
# TODO: Create function search_in_file(filename, word)
# TODO: Return list of line numbers where word appears
# TODO: Test with a file




# BONUS Exercise 22: Merge Files
# ------------------------------
print("\n--- BONUS Exercise 22: Merge Files ---")
# TODO: Create 3 text files
# TODO: Merge them into one file
# TODO: Keep original files intact




# BONUS Exercise 23: Config File Manager
# --------------------------------------
print("\n--- BONUS Exercise 23: Config File Manager ---")
# TODO: Create class ConfigManager
# TODO: Methods: save_config(dict), load_config()
# TODO: Use JSON format
# TODO: Test with settings dictionary




# Cleanup (optional)
print("\n--- Cleanup ---")
# TODO: Remove test files created during exercises
# Use os.remove() carefully!




print("\n" + "="*50)
print("Excellent! Move on to lesson13_exceptions.py")
print("="*50)
