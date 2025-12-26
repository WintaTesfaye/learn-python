"""
LESSON 12: File Handling
=========================
Learn to read from and write to files in Python.
"""

import os

# OPENING AND CLOSING FILES
# --------------------------
print("=== OPENING AND CLOSING FILES ===")

# Basic syntax: open(filename, mode)
# Modes: 'r' (read), 'w' (write), 'a' (append), 'x' (create)
# Add 'b' for binary mode, '+' for read and write

# Manual file handling (need to close)
# file = open('example.txt', 'r')
# content = file.read()
# file.close()

# READING FILES
# -------------
print("\n=== READING FILES ===")

# Create a sample file first
with open('sample.txt', 'w') as f:
    f.write("Line 1: Hello, World!\n")
    f.write("Line 2: Python is awesome!\n")
    f.write("Line 3: File handling is easy.\n")

# Method 1: read() - read entire file
with open('sample.txt', 'r') as file:
    content = file.read()
    print("Using read():")
    print(content)

# Method 2: readline() - read one line
with open('sample.txt', 'r') as file:
    print("\nUsing readline():")
    line1 = file.readline()
    line2 = file.readline()
    print(f"Line 1: {line1.strip()}")
    print(f"Line 2: {line2.strip()}")

# Method 3: readlines() - read all lines into a list
with open('sample.txt', 'r') as file:
    lines = file.readlines()
    print("\nUsing readlines():")
    for i, line in enumerate(lines, 1):
        print(f"{i}: {line.strip()}")

# Method 4: Iterate through file (most efficient)
with open('sample.txt', 'r') as file:
    print("\nIterating through file:")
    for line in file:
        print(line.strip())

# WRITING FILES
# -------------
print("\n=== WRITING FILES ===")

# Mode 'w' - overwrites file
with open('output.txt', 'w') as file:
    file.write("This is line 1\n")
    file.write("This is line 2\n")
    file.write("This is line 3\n")
print("Written to output.txt")

# Write multiple lines at once
lines = ["First line\n", "Second line\n", "Third line\n"]
with open('output2.txt', 'w') as file:
    file.writelines(lines)
print("Written to output2.txt")

# APPENDING TO FILES
# ------------------
print("\n=== APPENDING TO FILES ===")

# Mode 'a' - adds to end of file
with open('output.txt', 'a') as file:
    file.write("This is appended line 4\n")
    file.write("This is appended line 5\n")
print("Appended to output.txt")

# FILE POSITIONS
# --------------
print("\n=== FILE POSITIONS ===")

with open('sample.txt', 'r') as file:
    print(f"Current position: {file.tell()}")
    content = file.read(10)  # Read first 10 characters
    print(f"Read: {content}")
    print(f"Position after read: {file.tell()}")
    
    file.seek(0)  # Go back to beginning
    print(f"Position after seek(0): {file.tell()}")

# WORKING WITH PATHS
# ------------------
print("\n=== WORKING WITH PATHS ===")

# Check if file exists
print(f"sample.txt exists: {os.path.exists('sample.txt')}")
print(f"nonexistent.txt exists: {os.path.exists('nonexistent.txt')}")

# Get file information
if os.path.exists('sample.txt'):
    print(f"File size: {os.path.getsize('sample.txt')} bytes")
    print(f"Is file: {os.path.isfile('sample.txt')}")
    print(f"Is directory: {os.path.isdir('sample.txt')}")
    print(f"Absolute path: {os.path.abspath('sample.txt')}")

# DIRECTORY OPERATIONS
# --------------------
print("\n=== DIRECTORY OPERATIONS ===")

# Create directory
if not os.path.exists('test_folder'):
    os.mkdir('test_folder')
    print("Created test_folder")

# List files in directory
print(f"Files in current directory: {os.listdir('.')[:5]}")  # Show first 5

# Join paths (cross-platform)
file_path = os.path.join('test_folder', 'test.txt')
print(f"Joined path: {file_path}")

# EXCEPTION HANDLING WITH FILES
# ------------------------------
print("\n=== EXCEPTION HANDLING ===")

# Try to open a non-existent file
try:
    with open('nonexistent.txt', 'r') as file:
        content = file.read()
except FileNotFoundError:
    print("Error: File not found!")

# Handling different errors
try:
    with open('sample.txt', 'r') as file:
        content = file.read()
        result = int(content)  # This will fail
except FileNotFoundError:
    print("File not found")
except ValueError:
    print("Error: Cannot convert content to integer")
except Exception as e:
    print(f"Unexpected error: {e}")

# CSV FILES
# ---------
print("\n=== CSV FILES ===")

import csv

# Writing CSV
students = [
    ['Name', 'Age', 'Grade'],
    ['Alice', 20, 95],
    ['Bob', 22, 87],
    ['Charlie', 21, 92]
]

with open('students.csv', 'w', newline='') as file:
    writer = csv.writer(file)
    writer.writerows(students)
print("Written to students.csv")

# Reading CSV
with open('students.csv', 'r') as file:
    reader = csv.reader(file)
    print("\nReading students.csv:")
    for row in reader:
        print(row)

# CSV with dictionaries
with open('students_dict.csv', 'w', newline='') as file:
    fieldnames = ['Name', 'Age', 'Grade']
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    
    writer.writeheader()
    writer.writerow({'Name': 'Alice', 'Age': 20, 'Grade': 95})
    writer.writerow({'Name': 'Bob', 'Age': 22, 'Grade': 87})

# Read CSV as dictionary
with open('students_dict.csv', 'r') as file:
    reader = csv.DictReader(file)
    print("\nReading as dictionary:")
    for row in reader:
        print(f"{row['Name']} is {row['Age']} years old, grade: {row['Grade']}")

# JSON FILES
# ----------
print("\n=== JSON FILES ===")

import json

# Python object to JSON file
data = {
    'name': 'Alice',
    'age': 25,
    'city': 'New York',
    'hobbies': ['reading', 'coding', 'gaming']
}

# Write JSON
with open('data.json', 'w') as file:
    json.dump(data, file, indent=4)
print("Written to data.json")

# Read JSON
with open('data.json', 'r') as file:
    loaded_data = json.load(file)
    print(f"\nLoaded data: {loaded_data}")
    print(f"Name: {loaded_data['name']}")
    print(f"Hobbies: {loaded_data['hobbies']}")

# JSON string conversion
json_string = json.dumps(data, indent=2)
print(f"\nJSON string:\n{json_string}")

parsed_data = json.loads(json_string)
print(f"Parsed back: {parsed_data}")

# BINARY FILES
# ------------
print("\n=== BINARY FILES ===")

# Writing binary data
data = bytes([120, 3, 255, 0, 100])
with open('binary_data.bin', 'wb') as file:
    file.write(data)
print("Written binary data")

# Reading binary data
with open('binary_data.bin', 'rb') as file:
    binary_content = file.read()
    print(f"Binary content: {binary_content}")

# CONTEXT MANAGERS (with statement)
# ----------------------------------
print("\n=== CONTEXT MANAGERS ===")

# The 'with' statement automatically closes the file
with open('sample.txt', 'r') as file:
    content = file.read()
    print("File is open inside 'with' block")
# File is automatically closed here

# Multiple files
with open('sample.txt', 'r') as input_file, open('copy.txt', 'w') as output_file:
    content = input_file.read()
    output_file.write(content)
print("Copied sample.txt to copy.txt")

# PRACTICAL EXAMPLES
# ------------------
print("\n=== PRACTICAL EXAMPLES ===")

# Example 1: Count words in a file
def count_words(filename):
    try:
        with open(filename, 'r') as file:
            content = file.read()
            words = content.split()
            return len(words)
    except FileNotFoundError:
        return 0

word_count = count_words('sample.txt')
print(f"\nWord count in sample.txt: {word_count}")

# Example 2: Find and replace in file
def find_replace(filename, old_text, new_text):
    with open(filename, 'r') as file:
        content = file.read()
    
    content = content.replace(old_text, new_text)
    
    with open(filename, 'w') as file:
        file.write(content)

# Example 3: Read specific lines
def read_lines_range(filename, start, end):
    with open(filename, 'r') as file:
        lines = file.readlines()
        return lines[start:end]

lines = read_lines_range('sample.txt', 0, 2)
print(f"\nFirst 2 lines: {lines}")

# Example 4: Log file writer
def write_log(message, filename='app.log'):
    from datetime import datetime
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    with open(filename, 'a') as file:
        file.write(f"[{timestamp}] {message}\n")

write_log("Application started")
write_log("User logged in")
print("Log entries written to app.log")

# Example 5: Config file handler
def save_config(config_dict, filename='config.json'):
    with open(filename, 'w') as file:
        json.dump(config_dict, file, indent=4)

def load_config(filename='config.json'):
    try:
        with open(filename, 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        return {}

config = {'theme': 'dark', 'language': 'en', 'auto_save': True}
save_config(config)
loaded_config = load_config('config.json')
print(f"\nLoaded config: {loaded_config}")

# CLEANUP
# -------
print("\n=== CLEANUP ===")

# Remove test files (optional)
files_to_remove = ['sample.txt', 'output.txt', 'output2.txt', 'copy.txt', 
                   'students.csv', 'students_dict.csv', 'data.json', 
                   'binary_data.bin', 'config.json', 'app.log']

for filename in files_to_remove:
    if os.path.exists(filename):
        os.remove(filename)
        print(f"Removed {filename}")

if os.path.exists('test_folder'):
    os.rmdir('test_folder')
    print("Removed test_folder")

# EXERCISES
# ----------
# 1. Create a program that writes your name and age to a file
# 2. Read a file and count the number of lines
# 3. Copy contents from one file to another
# 4. Read a file and convert all text to uppercase, save to new file
# 5. Create a contact book that saves to and loads from a JSON file
# 6. Write a program to count frequency of each word in a file
# 7. Create a simple note-taking app that saves notes to files
# 8. Read a CSV file and calculate average of a numeric column
# 9. Create a log file that records timestamps and messages
# 10. Build a simple database using JSON to store student records

# Write your solutions below:
