
# ========================================================================
# Part 1: Python File I/O
# ========================================================================

# 1. What is File I/O?
#
# File I/O means File Input and Output.
#
# Input  -> Reading data from a file.
# Output -> Writing data into a file.
#
# Python allows us to:
#     Create files.
#     Read files.
#     Write data into files.
#     Append data to existing files.
#     Delete and rename files.
#
# Common file types:
#     .txt  -> Text files.
#     .csv  -> Comma-separated data.
#     .json -> Structured data.
#     .py   -> Python files.


# ========================================================================
# 2. open() Function
# ========================================================================

# open() is used to open a file.
#
# Syntax:
#     open(file, mode="r", encoding=None)
#
# file     -> Mandatory. File path or filename.
# mode     -> Optional. Specifies how the file should be opened.
# encoding -> Optional. Specifies text encoding.
#
# Returns:
#     A file object.
#
# Example:

file = open("sample.txt", "r", encoding="utf-8")

# Perform file operations here.

file.close()

# IMPORTANT:
# Always close a file after using it.
# The with statement handles closing automatically.


# ========================================================================
# 3. Different File Modes
# ========================================================================

# "r" -> Read mode.
#       Opens an existing file for reading.
#       Raises FileNotFoundError if the file does not exist.
#
# "w" -> Write mode.
#       Creates a new file if it does not exist.
#       Overwrites existing file content.
#
# "a" -> Append mode.
#       Creates a new file if it does not exist.
#       Adds new content at the end of the existing file.
#
# "x" -> Exclusive creation mode.
#       Creates a new file.
#       Raises FileExistsError if the file already exists.
#
# "r+" -> Read and write mode.
#        File must already exist.
#
# "w+" -> Read and write mode.
#        Creates file if absent; truncates existing content.
#
# "a+" -> Read and append mode.
#        Creates file if absent; writes at the end.
#
# "b" -> Binary mode (e.g. "rb", "wb").
#       Used for binary files such as images and PDFs.
#
# "t" -> Text mode (default).
#
# Examples:
#
# open("data.txt", "r")
# open("data.txt", "w")
# open("data.txt", "a")
# open("image.jpg", "rb")
# open("image_copy.jpg", "wb")


# ========================================================================
# 4. Reading Files - read()
# ========================================================================

# read() reads the contents of a file.
#
# Syntax:
#     file.read(size=-1)
#
# file -> File object.
# size -> Optional. Number of characters to read.
#        Default: -1 (reads entire file).
#
# Returns:
#     A STRING containing the file contents.

file = open("sample.txt", "w", encoding="utf-8")
file.write("Python is useful for AI.\n")
file.write("Python is easy to learn.")
file.close()

# Open file in read mode.

file = open("sample.txt", "r", encoding="utf-8")

content = file.read()

print(content)

file.close()

# Output:
# Python is useful for AI.
# Python is easy to learn.


# Reading only a specific number of characters.

file = open("sample.txt", "r", encoding="utf-8")

content = file.read(6)

print(content)

# Python

file.close()


# ========================================================================
# 5. readline() Method
# ========================================================================

# readline() reads ONE line at a time.
#
# Syntax:
#     file.readline(size=-1)
#
# size -> Optional. Maximum number of characters to read.
#
# Returns:
#     A STRING containing one line.
#     Returns an empty string at end of file.

file = open("sample.txt", "r", encoding="utf-8")

line1 = file.readline()
line2 = file.readline()

print(line1)
print(line2)

file.close()

# IMPORTANT:
# readline() includes the newline character (\n) if present.


# ========================================================================
# 6. readlines() Method
# ========================================================================

# readlines() reads all remaining lines into a list.
#
# Syntax:
#     file.readlines(hint=-1)
#
# hint -> Optional. Approximate number of characters to read.
#
# Returns:
#     A LIST of strings, where each string represents one line.

file = open("sample.txt", "r", encoding="utf-8")

lines = file.readlines()

print(lines)

file.close()

# Output:
# ['Python is useful for AI.\n',
#  'Python is easy to learn.']


# ========================================================================
# 7. Writing Files - write()
# ========================================================================

# write() writes a string into a file.
#
# Syntax:
#     file.write(string)
#
# string -> Mandatory. Content to write.
#
# Returns:
#     Number of characters written (integer).
#
# IMPORTANT:
# write() does not automatically add a newline.

file = open("output.txt", "w", encoding="utf-8")

result = file.write("Hello Python")

print(result)

# 12

file.close()

# Writing multiple lines.

file = open("output.txt", "w", encoding="utf-8")

file.write("Python\n")
file.write("Machine Learning\n")
file.write("Artificial Intelligence\n")

file.close()


# ========================================================================
# 8. writelines() Method
# ========================================================================

# writelines() writes multiple strings into a file.
#
# Syntax:
#     file.writelines(iterable)
#
# iterable -> Mandatory. Iterable containing strings.
#
# Returns:
#     None.
#
# IMPORTANT:
# writelines() does NOT automatically insert newline characters.

lines = [
    "Python\n",
    "Machine Learning\n",
    "Deep Learning\n"
]

file = open("output.txt", "w", encoding="utf-8")

file.writelines(lines)

file.close()


# ========================================================================
# 9. Append Mode
# ========================================================================

# Append mode adds content at the END of an existing file.
#
# Syntax:
#     open(filename, "a")
#
# Existing content is NOT overwritten.

file = open("output.txt", "a", encoding="utf-8")

file.write("Generative AI\n")

file.close()

# New content gets added at the end.


# ========================================================================
# 10. File Pointer - seek() and tell()
# ========================================================================

# A file pointer represents the current position in a file.
#
# tell():
#     Returns the current file pointer position.
#
# seek(offset, whence=0):
#     Moves the file pointer to a specified position.
#
# offset -> Mandatory. Number of bytes/positions to move.
# whence -> Optional. Reference position:
#           0 = Beginning of file (default).
#           1 = Current position.
#           2 = End of file.
#
# Returns:
#     tell() -> Current position (integer).
#     seek() -> New position (integer).

file = open("sample.txt", "r", encoding="utf-8")

print(file.tell())

# 0

print(file.read(6))

# Python

print(file.tell())

# 6

file.seek(0)

print(file.tell())

# 0

file.close()


# ========================================================================
# Part 2: The with Statement
# ========================================================================

# 1. What is the with statement?
#
# The with statement is used to manage resources automatically.
#
# In File I/O:
#     It automatically closes the file after the block finishes.
#
# Syntax:
#     with open(filename, mode) as file:
#         file operation
#
# No need to manually call file.close().
#
# This is called a context manager.

# Without with statement:

file = open("sample.txt", "r", encoding="utf-8")

content = file.read()

file.close()

# With statement:

with open("sample.txt", "r", encoding="utf-8") as file:
    content = file.read()
    print(content)

# File closes automatically after leaving the block.


# ========================================================================
# 2. Writing Using with
# ========================================================================

with open("notes.txt", "w", encoding="utf-8") as file:
    file.write("Learning Python File I/O.")

# File automatically closes here.


# ========================================================================
# 3. Reading Line by Line Using with
# ========================================================================

with open("notes.txt", "r", encoding="utf-8") as file:

    for line in file:
        print(line.strip())

# Reading line by line is memory-efficient for large files.


# ========================================================================
# Part 3: pathlib Module
# ========================================================================

# 1. What is pathlib?
#
# pathlib is a built-in Python module used to work with file paths.
#
# It provides an object-oriented way to handle:
#     File paths.
#     Directories.
#     File creation.
#     File deletion.
#     File reading and writing.
#
# Import:

from pathlib import Path

# Creating a Path object.

path = Path("sample.txt")

print(path)

# sample.txt


# ========================================================================
# 2. Checking Whether a File Exists
# ========================================================================

# exists():
#     Checks whether a file or directory exists.
#
# Syntax:
#     path.exists()
#
# Returns:
#     True or False.
#
# Takes no arguments.

path = Path("sample.txt")

print(path.exists())


# is_file():
#     Checks whether the path points to a file.

print(path.is_file())


# is_dir():
#     Checks whether the path points to a directory.

print(path.is_dir())


# ========================================================================
# 3. Getting File Information
# ========================================================================

path = Path("sample.txt")

# name -> File name including extension.

print(path.name)

# sample.txt

# stem -> File name without extension.

print(path.stem)

# sample

# suffix -> File extension.

print(path.suffix)

# .txt

# parent -> Parent directory.

print(path.parent)

# .


# ========================================================================
# 4. Creating Directories
# ========================================================================

# mkdir() creates a directory.
#
# Syntax:
#     path.mkdir(parents=False, exist_ok=False)
#
# parents -> Optional. Creates missing parent directories.
# exist_ok -> Optional. Does not raise an error if directory exists.
#
# Returns:
#     None.

folder = Path("data")

folder.mkdir(exist_ok=True)

# Creating nested directories.

folder = Path("data/processed/files")

folder.mkdir(parents=True, exist_ok=True)


# ========================================================================
# 5. Reading and Writing Using pathlib
# ========================================================================

# write_text():
#     Writes text into a file.
#
# Syntax:
#     path.write_text(data, encoding=None)
#
# data     -> Mandatory. String to write.
# encoding -> Optional. Text encoding.
#
# Returns:
#     Number of characters written.

path = Path("example.txt")

path.write_text("Python is useful for AI.", encoding="utf-8")


# read_text():
#     Reads the entire text file.
#
# Syntax:
#     path.read_text(encoding=None)
#
# encoding -> Optional.
#
# Returns:
#     A STRING containing file content.

content = path.read_text(encoding="utf-8")

print(content)


# ========================================================================
# 6. Listing Files in a Directory
# ========================================================================

# iterdir():
#     Returns an iterator of directory contents.
#
# Syntax:
#     path.iterdir()
#
# Returns:
#     An iterator of Path objects.

folder = Path(".")

for item in folder.iterdir():
    print(item)

# Listing only Python files.

for item in folder.glob("*.py"):
    print(item)

# glob(pattern) -> Finds paths matching a pattern.
#
# Example:
#     "*.txt" -> All text files.
#     "*.csv" -> All CSV files.
#     "*.json" -> All JSON files.


# ========================================================================
# 7. Deleting and Renaming Files
# ========================================================================

# unlink():
#     Deletes a file.
#
# Syntax:
#     path.unlink(missing_ok=False)
#
# missing_ok -> Optional. If True, no error if file is missing.
#
# Returns:
#     None.

# path = Path("example.txt")
# path.unlink()


# rename():
#     Renames or moves a file.
#
# Syntax:
#     path.rename(target)
#
# target -> Mandatory. New path.
#
# Returns:
#     New Path object.

# old_path = Path("old.txt")
# new_path = Path("new.txt")
# old_path.rename(new_path)


# ========================================================================
# Part 4: JSON Module
# ========================================================================

# 1. What is JSON?
#
# JSON = JavaScript Object Notation.
#
# JSON is a common format for storing and exchanging data.
#
# It is widely used in:
#     APIs.
#     AI model responses.
#     Configuration files.
#     Machine learning pipelines.
#     LLM applications.
#
# JSON looks similar to a Python dictionary.
#
# Example JSON:
#
# {
#     "name": "Alice",
#     "age": 22,
#     "is_student": true
# }
#
# IMPORTANT:
# JSON true  -> Python True
# JSON false -> Python False
# JSON null  -> Python None


# ========================================================================
# 2. Importing JSON
# ========================================================================

import json


# ========================================================================
# 3. json.dump()
# ========================================================================

# dump() writes Python data into a JSON FILE.
#
# Syntax:
#     json.dump(obj, file, indent=None, sort_keys=False)
#
# obj       -> Mandatory. Python object to convert.
# file      -> Mandatory. Open file object.
# indent    -> Optional. Number of spaces for formatting.
# sort_keys -> Optional. Sort dictionary keys alphabetically.
#
# Returns:
#     None.
#
# Python object -> JSON file.

student = {
    "name": "Alice",
    "age": 22,
    "course": "AI Engineering",
    "marks": [85, 90, 95]
}

with open("student.json", "w", encoding="utf-8") as file:
    json.dump(student, file, indent=4)

# JSON file gets created with formatted content.


# ========================================================================
# 4. json.load()
# ========================================================================

# load() reads JSON data from a FILE.
#
# Syntax:
#     json.load(file)
#
# file -> Mandatory. Open file object.
#
# Returns:
#     Converted Python object (usually dictionary or list).
#
# JSON file -> Python object.

with open("student.json", "r", encoding="utf-8") as file:
    data = json.load(file)

print(data)

print(data["name"])

# Alice

print(data["marks"])

# [85, 90, 95]


# ========================================================================
# 5. json.dumps()
# ========================================================================

# dumps() converts a Python object into a JSON STRING.
#
# Syntax:
#     json.dumps(obj, indent=None, sort_keys=False)
#
# obj       -> Mandatory. Python object.
# indent    -> Optional. Formatting spaces.
# sort_keys -> Optional. Sort keys alphabetically.
#
# Returns:
#     JSON STRING.
#
# Python object -> JSON string.

student = {
    "name": "Alice",
    "age": 22,
    "course": "AI"
}

json_string = json.dumps(student, indent=4)

print(json_string)

print(type(json_string))

# <class 'str'>


# ========================================================================
# 6. json.loads()
# ========================================================================

# loads() converts a JSON STRING into a Python object.
#
# Syntax:
#     json.loads(json_string)
#
# json_string -> Mandatory. Valid JSON string.
#
# Returns:
#     Python object.
#
# JSON string -> Python object.

json_string = '{"name": "Alice", "age": 22}'

data = json.loads(json_string)

print(data)

print(type(data))

# <class 'dict'>

print(data["name"])

# Alice


# ========================================================================
# 7. Difference Between dump, load, dumps and loads
# ========================================================================

# dump()  -> Python object to JSON FILE.
# load()  -> JSON FILE to Python object.
# dumps() -> Python object to JSON STRING.
# loads() -> JSON STRING to Python object.
#
# Remember:
#     dump  -> File output.
#     load  -> File input.
#     dumps -> String output.
#     loads -> String input.


# ========================================================================
# 8. JSON Data Types
# ========================================================================

# Python                 JSON
#
# dict                   object
# list                   array
# str                    string
# int                    number
# float                  number
# True                   true
# False                  false
# None                   null

data = {
    "name": "Alice",
    "age": 22,
    "score": 95.5,
    "active": True,
    "address": None,
    "skills": ["Python", "AI", "ML"]
}

json_string = json.dumps(data, indent=4)

print(json_string)


# ========================================================================
# 9. Handling JSON Errors
# ========================================================================

# json.JSONDecodeError occurs when JSON data is invalid.

invalid_json = '{"name": "Alice", "age": }'

try:
    data = json.loads(invalid_json)

except json.JSONDecodeError as e:
    print("Invalid JSON:", e)

# Common JSON-related errors:
#
# json.JSONDecodeError -> Invalid JSON format.
# FileNotFoundError    -> JSON file does not exist.
# PermissionError      -> No permission to access file.


# ========================================================================
# Part 5: CSV Module
# ========================================================================

# 1. What is CSV?
#
# CSV = Comma-Separated Values.
#
# It stores tabular data in rows and columns.
#
# Example:
#
# name,age,marks
# Alice,22,85
# Bob,25,95
# John,28,75
#
# CSV is commonly used for:
#     Machine learning datasets.
#     Data analysis.
#     Training data.
#     Exporting and importing spreadsheets.


# ========================================================================
# 2. Importing CSV
# ========================================================================

import csv


# ========================================================================
# 3. csv.reader()
# ========================================================================

# reader() reads CSV data row by row.
#
# Syntax:
#     csv.reader(file, delimiter=",")
#
# file      -> Mandatory. Open file object.
# delimiter -> Optional. Character separating columns (default: comma).
#
# Returns:
#     CSV reader iterator.
#
# Each row is returned as a LIST of strings.

# First create a CSV file.

with open("students.csv", "w", newline="", encoding="utf-8") as file:

    writer = csv.writer(file)

    writer.writerow(["name", "age", "marks"])
    writer.writerow(["Alice", 22, 85])
    writer.writerow(["Bob", 25, 95])
    writer.writerow(["John", 28, 75])


# Read CSV file.

with open("students.csv", "r", newline="", encoding="utf-8") as file:

    reader = csv.reader(file)

    for row in reader:
        print(row)

# Output:
# ['name', 'age', 'marks']
# ['Alice', '22', '85']
# ['Bob', '25', '95']
# ['John', '28', '75']

# IMPORTANT:
# CSV reader returns values as strings by default.
# Convert values to int or float when required.


# ========================================================================
# 4. csv.writer()
# ========================================================================

# writer() creates a CSV writer object.
#
# Syntax:
#     csv.writer(file, delimiter=",")
#
# file      -> Mandatory. Open file object.
# delimiter -> Optional. Column separator.
#
# Returns:
#     CSV writer object.
#
# Important methods:
#     writer.writerow(row)  -> Writes one row.
#     writer.writerows(rows) -> Writes multiple rows.
#
# Both methods return None.

rows = [
    ["name", "marks"],
    ["Alice", 85],
    ["Bob", 95],
    ["John", 75]
]

with open("marks.csv", "w", newline="", encoding="utf-8") as file:

    writer = csv.writer(file)

    writer.writerow(["name", "marks"])

    writer.writerow(["Alice", 85])

    writer.writerows([
        ["Bob", 95],
        ["John", 75]
    ])


# ========================================================================
# 5. csv.DictReader()
# ========================================================================

# DictReader reads each CSV row as a dictionary.
#
# Syntax:
#     csv.DictReader(file, delimiter=",")
#
# file      -> Mandatory. Open file object.
# delimiter -> Optional.
#
# Returns:
#     DictReader iterator.
#
# Each row is returned as a dictionary.
# The first row is treated as column headers by default.

with open("students.csv", "r", newline="", encoding="utf-8") as file:

    reader = csv.DictReader(file)

    for row in reader:
        print(row)

# Output:
# {'name': 'Alice', 'age': '22', 'marks': '85'}
# {'name': 'Bob', 'age': '25', 'marks': '95'}
# {'name': 'John', 'age': '28', 'marks': '75'}

# Accessing individual columns.

with open("students.csv", "r", newline="", encoding="utf-8") as file:

    reader = csv.DictReader(file)

    for row in reader:
        print(row["name"], row["marks"])


# ========================================================================
# 6. csv.DictWriter()
# ========================================================================

# DictWriter writes dictionaries into a CSV file.
#
# Syntax:
#     csv.DictWriter(file, fieldnames, delimiter=",")
#
# file       -> Mandatory. Open file object.
# fieldnames -> Mandatory. List of column names.
# delimiter  -> Optional.
#
# Returns:
#     DictWriter object.
#
# Important methods:
#     writeheader()    -> Writes column headers.
#     writerow(row)    -> Writes one dictionary.
#     writerows(rows)  -> Writes multiple dictionaries.

students = [
    {"name": "Alice", "age": 22, "marks": 85},
    {"name": "Bob", "age": 25, "marks": 95},
    {"name": "John", "age": 28, "marks": 75}
]

with open("students_dict.csv", "w", newline="", encoding="utf-8") as file:

    fieldnames = ["name", "age", "marks"]

    writer = csv.DictWriter(
        file,
        fieldnames=fieldnames
    )

    writer.writeheader()

    writer.writerows(students)


# ========================================================================
# 7. Difference Between reader and DictReader
# ========================================================================

# csv.reader():
#     Returns each row as a LIST.
#
# csv.DictReader():
#     Returns each row as a DICTIONARY.
#
# reader output:
#     ['Alice', '22', '85']
#
# DictReader output:
#     {'name': 'Alice', 'age': '22', 'marks': '85'}


# ========================================================================
# Part 6: Error Handling
# ========================================================================

# 1. What are Errors and Exceptions?
#
# Errors occur when something goes wrong during program execution.
#
# Examples:
#     Division by zero.
#     Accessing a missing file.
#     Accessing a missing dictionary key.
#     Converting invalid data types.
#
# Exception handling prevents the program from terminating
# unexpectedly and allows us to handle errors gracefully.


# ========================================================================
# 2. Common Python Exceptions
# ========================================================================

# ZeroDivisionError:
#     Dividing a number by zero.

# TypeError:
#     Performing an operation on incompatible data types.

# ValueError:
#     Correct data type but invalid value.

# IndexError:
#     Accessing an invalid list index.

# KeyError:
#     Accessing a missing dictionary key.

# FileNotFoundError:
#     Trying to open a file that does not exist.

# NameError:
#     Using a variable that has not been defined.

# AttributeError:
#     Accessing an attribute or method that does not exist.

# ImportError:
#     An import cannot be completed.

# ModuleNotFoundError:
#     A module cannot be found.


# ========================================================================
# 3. try and except
# ========================================================================

# try:
#     Code that might produce an exception.
#
# except:
#     Code that handles the exception.
#
# Syntax:
#
# try:
#     risky_code
# except ExceptionType:
#     handling_code

# Example:

try:
    result = 10 / 0

except ZeroDivisionError:
    print("Cannot divide by zero.")

# Output:
# Cannot divide by zero.


# ========================================================================
# 4. Handling Different Exceptions
# ========================================================================

# We can use multiple except blocks.
#
# Python executes the matching except block.

try:
    number = int("abc")

except ValueError:
    print("Invalid number.")

except TypeError:
    print("Incorrect data type.")

# Output:
# Invalid number.


# ========================================================================
# 5. Catching the Exception Object
# ========================================================================

# Syntax:
#     except ExceptionType as variable:
#
# The exception object contains information about the error.

try:
    result = 10 / 0

except ZeroDivisionError as e:
    print("Error occurred:", e)

# Error occurred: division by zero


# ========================================================================
# 6. Catching Multiple Exceptions in One Block
# ========================================================================

# Multiple exception types can be grouped into a tuple.

try:
    number = int("abc")

except (ValueError, TypeError) as e:
    print("Error:", e)


# ========================================================================
# 7. Generic Exception Handling
# ========================================================================

# Exception is the base class for most built-in exceptions.
#
# It can catch many different exceptions.
#
# Use specific exceptions whenever possible.
# Generic handling can hide unexpected programming errors.

try:
    result = 10 / 0

except Exception as e:
    print("Something went wrong:", e)


# ========================================================================
# 8. else Block
# ========================================================================

# else executes ONLY when the try block completes successfully.
#
# Syntax:
#
# try:
#     risky_code
# except ExceptionType:
#     error_handling
# else:
#     success_code

try:
    number = int("100")

except ValueError:
    print("Invalid number.")

else:
    print("Conversion successful.")
    print(number)

# Output:
# Conversion successful.
# 100


# ========================================================================
# 9. finally Block
# ========================================================================

# finally executes whether an exception occurs or not.
#
# It is commonly used for cleanup operations.
#
# Syntax:
#
# try:
#     risky_code
# except:
#     error_handling
# finally:
#     cleanup_code

try:
    number = 10 / 2

except ZeroDivisionError:
    print("Cannot divide by zero.")

finally:
    print("Execution completed.")

# Output:
# Execution completed.


# ========================================================================
# 10. Complete try-except-else-finally
# ========================================================================

# try     -> Executes risky code.
# except  -> Executes if a matching exception occurs.
# else    -> Executes if no exception occurs in try.
# finally -> Executes whether exception occurs or not.

try:

    number = int("100")

    result = 100 / number

except ValueError:
    print("Invalid number.")

except ZeroDivisionError:
    print("Cannot divide by zero.")

else:
    print("Result:", result)

finally:
    print("Program execution finished.")

# Output:
# Result: 1.0
# Program execution finished.


# ========================================================================
# 11. Raising Exceptions - raise
# ========================================================================

# raise is used to manually generate an exception.
#
# Syntax:
#     raise ExceptionType("error message")
#
# It is useful when we want to validate input or stop execution
# when a condition is not satisfied.

# Example:

age = -5

if age < 0:
    raise ValueError("Age cannot be negative.")


# NOTE:
# The above example intentionally raises an exception.
# When running the complete notes file, comment it out
# or execute it separately.


# ========================================================================
# 12. Raising Exceptions Inside Functions
# ========================================================================

def calculate_square_root(number):

    if number < 0:
        raise ValueError("Number cannot be negative.")

    return number ** 0.5


print(calculate_square_root(25))

# 5.0

# Handling the manually raised exception.

try:
    print(calculate_square_root(-10))

except ValueError as e:
    print("Error:", e)


# ========================================================================
# 13. Re-raising Exceptions
# ========================================================================

# raise without an argument re-raises the current exception.
#
# It is used inside an except block.

try:
    result = 10 / 0

except ZeroDivisionError:
    print("Logging the error.")
    raise

# The original exception is raised again.


# ========================================================================
# 14. Custom Exceptions
# ========================================================================

# We can create our own exception classes.
#
# Custom exceptions should generally inherit from Exception.

class InvalidMarksError(Exception):
    pass


def check_marks(marks):

    if marks < 0 or marks > 100:
        raise InvalidMarksError("Marks must be between 0 and 100.")

    return "Valid marks"


try:
    print(check_marks(85))

    print(check_marks(150))

except InvalidMarksError as e:
    print("Error:", e)

# Output:
# Valid marks
# Error: Marks must be between 0 and 100.


# ========================================================================
# Part 7: Practical AI Engineering Examples
# ========================================================================


# ------------------------------------------------------------------------
# 1. Saving AI Model Configuration as JSON
# ------------------------------------------------------------------------

import json

model_config = {
    "model_name": "GPT",
    "temperature": 0.7,
    "max_tokens": 1000,
    "top_p": 0.9
}

# Save configuration.

with open("model_config.json", "w", encoding="utf-8") as file:
    json.dump(model_config, file, indent=4)

# Load configuration.

with open("model_config.json", "r", encoding="utf-8") as file:
    loaded_config = json.load(file)

print(loaded_config)

print(loaded_config["model_name"])


# ------------------------------------------------------------------------
# 2. Handling Missing Configuration Files
# ------------------------------------------------------------------------

from pathlib import Path
import json

config_path = Path("model_config.json")

try:

    with config_path.open("r", encoding="utf-8") as file:
        config = json.load(file)

except FileNotFoundError:
    print("Configuration file not found.")

except json.JSONDecodeError:
    print("Configuration file contains invalid JSON.")

else:
    print("Configuration loaded successfully.")


# ------------------------------------------------------------------------
# 3. Reading an AI Dataset from CSV
# ------------------------------------------------------------------------

import csv

dataset = []

with open("students.csv", "r", newline="", encoding="utf-8") as file:

    reader = csv.DictReader(file)

    for row in reader:

        dataset.append({
            "name": row["name"],
            "age": int(row["age"]),
            "marks": float(row["marks"])
        })

print(dataset)

# CSV values are strings by default.
# Convert numerical columns into int or float when required.


# ------------------------------------------------------------------------
# 4. Handling Invalid Dataset Values
# ------------------------------------------------------------------------

data = [
    {"name": "Alice", "marks": "85"},
    {"name": "Bob", "marks": "invalid"},
    {"name": "John", "marks": "75"}
]

valid_records = []

for record in data:

    try:
        marks = float(record["marks"])

    except ValueError:
        print("Invalid marks for:", record["name"])

    else:
        valid_records.append({
            "name": record["name"],
            "marks": marks
        })

print(valid_records)

# Invalid records are skipped.
# Valid records are retained.


# ------------------------------------------------------------------------
# 5. Text Dataset Preprocessing and Saving
# ------------------------------------------------------------------------

import json

documents = [
    "  PYTHON IS USEFUL  ",
    "  AI IS POWERFUL  ",
    "  MACHINE LEARNING  "
]

cleaned_documents = [
    document.strip().lower()
    for document in documents
]

with open("cleaned_data.json", "w", encoding="utf-8") as file:
    json.dump(cleaned_documents, file, indent=4)

print(cleaned_documents)


# ------------------------------------------------------------------------
# 6. Creating Directories for an ML Project
# ------------------------------------------------------------------------

from pathlib import Path

# Create project directories.

data_dir = Path("ml_project/data")
models_dir = Path("ml_project/models")
logs_dir = Path("ml_project/logs")

data_dir.mkdir(parents=True, exist_ok=True)
models_dir.mkdir(parents=True, exist_ok=True)
logs_dir.mkdir(parents=True, exist_ok=True)

print("Project directories created.")

# Example project structure:
#
# ml_project/
#     data/
#     models/
#     logs/


# ------------------------------------------------------------------------
# 7. Handling API Response Errors
# ------------------------------------------------------------------------

api_response = {
    "status": "success",
    "data": {
        "prediction": "Cat",
        "confidence": 0.95
    }
}

try:

    prediction = api_response["data"]["prediction"]
    confidence = api_response["data"]["confidence"]

except KeyError as e:
    print("Missing API response field:", e)

else:
    print("Prediction:", prediction)
    print("Confidence:", confidence)


# ========================================================================
# Part 8: Quick Revision
# ========================================================================

# FILE I/O
#
# open(file, mode="r", encoding=None)
# -> Opens a file and returns a file object.
# -> file mandatory; mode and encoding optional.
#
# file.read(size=-1)
# -> Returns file content as a STRING.
# -> size optional; default -1 (entire remaining file).
#
# file.readline(size=-1)
# -> Returns ONE LINE as a STRING.
# -> size optional.
#
# file.readlines(hint=-1)
# -> Returns remaining lines as a LIST of strings.
# -> hint optional.
#
# file.write(string)
# -> Writes a STRING and returns number of characters written.
# -> string mandatory.
#
# file.writelines(iterable)
# -> Writes multiple strings and returns None.
# -> iterable mandatory.
#
# file.seek(offset, whence=0)
# -> Moves file pointer and returns new position.
# -> offset mandatory; whence optional.
#
# file.tell()
# -> Returns current file pointer position.
# -> No arguments.
#
# file.close()
# -> Closes the file.
# -> No arguments; returns None.
#
# with open(file, mode) as f:
# -> Opens file using a context manager and closes it automatically.


# PATHLIB
#
# Path(path)
# -> Creates and returns a Path object; path mandatory.
#
# path.exists()
# -> Returns True/False; no arguments.
#
# path.is_file()
# -> Returns True/False; no arguments.
#
# path.is_dir()
# -> Returns True/False; no arguments.
#
# path.mkdir(parents=False, exist_ok=False)
# -> Creates a directory; both arguments optional.
# -> Returns None.
#
# path.read_text(encoding=None)
# -> Reads file and returns a STRING; encoding optional.
#
# path.write_text(data, encoding=None)
# -> Writes text and returns number of characters written.
# -> data mandatory; encoding optional.
#
# path.iterdir()
# -> Returns an iterator of directory contents; no arguments.
#
# path.glob(pattern)
# -> Returns an iterator of matching paths; pattern mandatory.
#
# path.unlink(missing_ok=False)
# -> Deletes a file; missing_ok optional; returns None.
#
# path.rename(target)
# -> Renames/moves a path; target mandatory; returns new Path.
#
# path.name / path.stem / path.suffix / path.parent
# -> Properties (not methods); no parentheses required.


# JSON MODULE
#
# json.dump(obj, file, indent=None, sort_keys=False)
# -> Writes Python object into JSON FILE; returns None.
# -> obj and file mandatory; indent and sort_keys optional.
#
# json.load(file)
# -> Reads JSON FILE and returns Python object.
# -> file mandatory.
#
# json.dumps(obj, indent=None, sort_keys=False)
# -> Converts Python object into JSON STRING.
# -> Returns string; obj mandatory; other arguments optional.
#
# json.loads(json_string)
# -> Converts JSON STRING into Python object.
# -> Returns dict/list/etc.; JSON string mandatory.


# CSV MODULE
#
# csv.reader(file, delimiter=",")
# -> Returns CSV reader iterator; file mandatory, delimiter optional.
#
# csv.writer(file, delimiter=",")
# -> Returns CSV writer object; file mandatory, delimiter optional.
#
# writer.writerow(row)
# -> Writes one row; row mandatory; returns None.
#
# writer.writerows(rows)
# -> Writes multiple rows; rows mandatory; returns None.
#
# csv.DictReader(file, delimiter=",")
# -> Returns DictReader iterator; file mandatory, delimiter optional.
#
# csv.DictWriter(file, fieldnames, delimiter=",")
# -> Returns DictWriter object; file and fieldnames mandatory.
# -> delimiter optional.
#
# writer.writeheader()
# -> Writes column headers; no arguments; returns None.
#
# writer.writerow(dictionary)
# -> Writes one dictionary row; dictionary mandatory; returns None.
#
# writer.writerows(iterable)
# -> Writes multiple dictionary rows; iterable mandatory; returns None.


# ERROR HANDLING
#
# try:
# -> Contains code that might raise an exception.
#
# except ExceptionType as e:
# -> Handles a matching exception; exception type required, as e optional.
#
# else:
# -> Executes only if try completes without an exception.
#
# finally:
# -> Executes whether an exception occurs or not.
#
# raise ExceptionType("message")
# -> Manually raises an exception; exception type mandatory.
#
# raise
# -> Re-raises the currently handled exception; no arguments.
#
# class MyError(Exception):
# -> Creates a custom exception class.


# ========================================================================
# END OF FILE I/O, JSON, CSV AND ERROR HANDLING NOTES
# ========================================================================
