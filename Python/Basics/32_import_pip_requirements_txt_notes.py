
# ============================================================
# PYTHON NOTES: MODULES, IMPORTS, PIP & REQUIREMENTS.TXT
# ============================================================


# ============================================================
# 1. MODULES IN PYTHON
# ============================================================

# A module is a Python file containing reusable code.
# It can contain:
# - Variables
# - Functions
# - Classes
# - Other Python statements

# Example:
# Suppose we have a file named calculator.py

# calculator.py
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

PI = 3.14159


# We can reuse this code in another Python file
# instead of writing the same functions again.


# ============================================================
# 2. TYPES OF MODULES
# ============================================================

# 1. Built-in / Standard Library Modules
#    These come with Python.
#    Examples: math, random, os, datetime, json

# 2. User-defined Modules
#    These are Python files created by us.
#    Example: calculator.py

# 3. Third-party Modules
#    These are created by other developers.
#    They are usually installed using pip.
#    Examples: numpy, pandas, requests, matplotlib


# ============================================================
# 3. IMPORTING MODULES
# ============================================================

# METHOD 1: Import the complete module

import math

print(math.sqrt(25))
# Output: 5.0

print(math.pi)
# Output: 3.141592653589793

# Syntax:
# import module_name
#
# Access members using:
# module_name.function_name()


# METHOD 2: Import a specific function or variable

from math import sqrt, pi

print(sqrt(36))
# Output: 6.0

print(pi)
# Output: 3.141592653589793

# Syntax:
# from module_name import name1, name2
#
# Now we can use the imported names directly.


# METHOD 3: Import with an alias

import math as m

print(m.factorial(5))
# Output: 120

# Syntax:
# import module_name as alias
#
# Useful when a module has a long name
# or when we want a shorter name.


# METHOD 4: Import a specific function with an alias

from math import factorial as fact

print(fact(4))
# Output: 24

# Syntax:
# from module_name import function_name as alias


# METHOD 5: Import everything (generally avoid this)

# from math import *

# This imports many names directly.
# It can cause naming conflicts and make code harder to understand.
# Prefer importing the module or specific names.


# ============================================================
# 4. USEFUL STANDARD LIBRARY MODULES
# ============================================================

# MATH MODULE

import math

print(math.sqrt(64))       # 8.0
print(math.ceil(4.2))      # 5
print(math.floor(4.8))     # 4
print(math.factorial(5))   # 120


# RANDOM MODULE

import random

print(random.randint(1, 10))
# Random integer between 1 and 10, inclusive.

print(random.choice(["cat", "dog", "bird"]))
# Random item from the list.


# DATETIME MODULE

import datetime

today = datetime.date.today()
print(today)

current_time = datetime.datetime.now()
print(current_time)


# OS MODULE

import os

print(os.getcwd())
# Displays the current working directory.

print(os.listdir())
# Displays files and folders in the current directory.


# JSON MODULE

import json

student = {"name": "Aarav", "score": 95}

json_text = json.dumps(student)

print(json_text)
# Output: {"name": "Aarav", "score": 95}


# ============================================================
# 5. CREATING YOUR OWN MODULE
# ============================================================

# Suppose our project has these two files:

# project/
#     main.py
#     helper.py


# helper.py
def greet(name):
    return f"Hello, {name}!"

def square(number):
    return number ** 2


# main.py
# from helper import greet, square

# print(greet("Aarav"))
# Output: Hello, Aarav!

# print(square(5))
# Output: 25

# IMPORTANT:
# Both files should be in the same folder for this simple example
# to work without additional package setup.


# ============================================================
# 6. THE __name__ VARIABLE
# ============================================================

# Python automatically creates a special variable called __name__.

# When a file is run directly:
# __name__ == "__main__"

# When a file is imported:
# __name__ is usually the module's name.


# Example: helper.py

def greet_user(name):
    print(f"Welcome, {name}!")

if __name__ == "__main__":
    greet_user("Aarav")

# If helper.py is run directly:
# Output: Welcome, Aarav!

# If helper.py is imported into another file:
# The code inside this if block does not run automatically.

# WHY USE IT?
# It lets us write test code or examples in a module
# without running them whenever the module is imported.


# ============================================================
# 7. PACKAGES IN PYTHON
# ============================================================

# A package is a way to organize related Python modules
# inside a directory.

# Example project structure:

# my_project/
#     main.py
#     tools/
#         __init__.py
#         calculator.py
#         greetings.py

# calculator.py
def multiply(a, b):
    return a * b

# greetings.py
def say_hello():
    return "Hello!"

# Importing from a package:

# from tools.calculator import multiply
# from tools.greetings import say_hello

# print(multiply(4, 5))
# Output: 20

# print(say_hello())
# Output: Hello!

# __init__.py:
# Traditionally marks a directory as a regular Python package.
# It can also contain package initialization code.
# Modern Python also supports namespace packages without it.


# ============================================================
# 8. WHAT IS PIP?
# ============================================================

# pip is Python's package installer.
# It helps us install and manage third-party packages.

# Examples of third-party packages:
# numpy
# pandas
# matplotlib
# requests
# scikit-learn

# IMPORTANT:
# pip commands are typed in the TERMINAL / COMMAND PROMPT.
# They are not normal Python statements.

# Install a package:
#
# python -m pip install numpy

# Install a particular version:
#
# python -m pip install numpy==2.0.0

# Upgrade a package:
#
# python -m pip install --upgrade numpy

# Uninstall a package:
#
# python -m pip uninstall numpy

# Display installed packages:
#
# python -m pip list

# Display information about a package:
#
# python -m pip show numpy

# Check pip version:
#
# python -m pip --version

# WHY USE "python -m pip"?
# It helps ensure pip runs using the Python interpreter
# selected by the "python" command.


# ============================================================
# 9. IMPORTING THIRD-PARTY PACKAGES
# ============================================================

# First install the package in the terminal:
#
# python -m pip install numpy

# Then import it in a Python file:

# import numpy as np

# numbers = np.array([10, 20, 30])

# print(numbers)
# Output: [10 20 30]

# IMPORTANT:
# Installation name and import name can be different.

# Example:
# Install using: python -m pip install scikit-learn
# Import using:  import sklearn

# Another example:
# Install using: python -m pip install pillow
# Import using:  from PIL import Image


# ============================================================
# 10. VIRTUAL ENVIRONMENTS
# ============================================================

# A virtual environment is an isolated Python environment
# for a particular project.

# WHY USE IT?
# Different projects may need different package versions.

# Example:
# Project A may need one version of pandas.
# Project B may need another version of pandas.
# Virtual environments keep their dependencies separate.

# Create a virtual environment in the terminal:

# Windows:
# python -m venv .venv

# macOS / Linux:
# python3 -m venv .venv

# Activate it:

# Windows Command Prompt:
# .venv\Scripts\activate

# Windows PowerShell:
# .venv\Scripts\Activate.ps1

# macOS / Linux:
# source .venv/bin/activate

# Install packages inside the activated environment:
#
# python -m pip install numpy pandas

# Deactivate the environment:
#
# deactivate

# NOTE:
# Usually, each project should have its own virtual environment.
# The .venv folder should generally not be uploaded to GitHub.


# ============================================================
# 11. WHAT IS requirements.txt?
# ============================================================

# requirements.txt is a text file that lists
# the Python packages a project needs.

# Example requirements.txt:

# numpy==2.0.0
# pandas==2.2.2
# matplotlib==3.9.0
# requests==2.32.3

# WHY USE IT?
# Imagine sharing your AI project with another developer.
# They need to install the same dependencies.

# Instead of telling them to install each package separately,
# they can install everything from requirements.txt.


# ============================================================
# 12. CREATING requirements.txt
# ============================================================

# METHOD 1: Save all installed packages

# Run in terminal:
#
# python -m pip freeze > requirements.txt

# This writes installed package versions
# into requirements.txt.

# Example output might look like:
#
# numpy==2.0.0
# pandas==2.2.2
# requests==2.32.3

# NOTE:
# pip freeze includes packages from the active environment.
# Use a project-specific virtual environment to avoid
# listing unrelated packages.


# METHOD 2: Create it manually

# Create a file named requirements.txt.

# Add only the packages your project needs:

# numpy
# pandas
# matplotlib
# scikit-learn

# You can also specify versions:

# numpy==2.0.0
# pandas>=2.2
# requests<3.0


# ============================================================
# 13. INSTALLING FROM requirements.txt
# ============================================================

# Suppose another developer downloads your project.

# They can create and activate a virtual environment first.

# Then run this command in the terminal:

# python -m pip install -r requirements.txt

# WHAT DOES -r MEAN?
# It tells pip to read package requirements from a file.

# This installs all packages listed in requirements.txt.

# To update packages according to the file:

# python -m pip install --upgrade -r requirements.txt


# ============================================================
# 14. VERSION SPECIFIERS
# ============================================================

# Different operators control package versions.

# package==2.0.0
# Exactly version 2.0.0

# package>=2.0.0
# Version 2.0.0 or newer

# package<=2.0.0
# Version 2.0.0 or older

# package>2.0.0
# Newer than 2.0.0

# package<2.0.0
# Older than 2.0.0

# package!=2.0.0
# Any version except 2.0.0

# Example:

# numpy==2.0.0
# pandas>=2.2.0
# requests<3.0


# ============================================================
# 15. COMMON IMPORT ERRORS
# ============================================================

# ERROR 1: ModuleNotFoundError

# Example:
# import pandas

# If pandas is not installed in the active environment,
# Python may show ModuleNotFoundError.

# Solution in terminal:
# python -m pip install pandas


# ERROR 2: ImportError

# Happens when Python cannot import a requested name
# from a module.

# Example:
# from math import unknown_function

# Solution:
# Check the function or variable name.


# ERROR 3: Naming conflicts

# Avoid naming your own files after standard library modules.

# BAD file names:
# random.py
# json.py
# math.py

# These names can interfere with importing the actual modules.

# BETTER file names:
# random_helpers.py
# json_tools.py
# math_operations.py


# ============================================================
# 16. PRACTICAL AI ENGINEERING PROJECT STRUCTURE
# ============================================================

# Example project structure:

# ai_project/
#     .venv/
#     data/
#         dataset.csv
#     models/
#     src/
#         __init__.py
#         preprocessing.py
#         training.py
#         evaluation.py
#     main.py
#     requirements.txt
#     README.md

# preprocessing.py:
# def clean_data(data):
#     return data

# training.py:
# def train_model(data):
#     print("Training model...")
    
# evaluation.py:
# def evaluate_model(model, data):
#     print("Evaluating model...")

# main.py:
# from src.preprocessing import clean_data
# from src.training import train_model
# from src.evaluation import evaluate_model

# data = [1, 2, 3]

# cleaned_data = clean_data(data)
# train_model(cleaned_data)
# evaluate_model("model", cleaned_data)

# requirements.txt:
# numpy
# pandas
# scikit-learn

# This structure keeps code organized and reusable.


# ============================================================
# 17. QUICK REVISION
# ============================================================

# -------------------------
# MODULES AND IMPORTS
# -------------------------

# 1. import module_name
#    Imports the complete module.
#    Arguments: module_name is mandatory.
#    Return: None (the module is made available under its name).

#    Example:
#    import math
#    math.sqrt(25)

# 2. from module_name import name
#    Imports a specific name from a module.
#    Arguments: module_name and name are mandatory.
#    Return: None (the imported name becomes available directly).

#    Example:
#    from math import sqrt
#    sqrt(25)

# 3. import module_name as alias
#    Imports a module with another name.
#    Arguments: module_name and alias are mandatory.
#    Return: None.

#    Example:
#    import numpy as np

# 4. from module_name import name as alias
#    Imports a specific name with an alias.
#    Arguments: module_name, name and alias are mandatory.
#    Return: None.

#    Example:
#    from math import factorial as fact

# 5. if __name__ == "__main__":
#    Runs a block only when the file is executed directly.
#    Arguments: None.
#    Return: None (it controls execution).

# -------------------------
# PIP COMMANDS
# -------------------------

# These are TERMINAL commands, not Python functions.

# 1. python -m pip install package_name
#    Installs a package.
#    Argument: package_name is mandatory.
#    Return: Terminal output / installation status.

# 2. python -m pip uninstall package_name
#    Uninstalls a package.
#    Argument: package_name is mandatory.
#    Return: Terminal output / uninstallation status.

# 3. python -m pip list
#    Lists installed packages.
#    Arguments: None required.
#    Return: Displays a package list in the terminal.

# 4. python -m pip show package_name
#    Shows package information.
#    Argument: package_name is mandatory.
#    Return: Displays package details in the terminal.

# 5. python -m pip freeze
#    Lists installed packages with versions.
#    Arguments: None required.
#    Return: Prints package requirements.

# 6. python -m pip freeze > requirements.txt
#    Saves installed package versions to a file.
#    Return: Creates or overwrites requirements.txt.

# 7. python -m pip install -r requirements.txt
#    Installs packages listed in a file.
#    Argument: requirements.txt file path is mandatory.
#    Return: Terminal output / installation status.

# -------------------------
# VIRTUAL ENVIRONMENTS
# -------------------------

# 1. python -m venv .venv
#    Creates a virtual environment.
#    Arguments: .venv is the environment folder name.
#    Return: Creates the environment folder.

# 2. activate command
#    Activates the virtual environment.
#    Arguments: Depends on operating system and terminal.
#    Return: Changes the active terminal environment.

# 3. deactivate
#    Deactivates the active virtual environment.
#    Arguments: None.
#    Return: Restores the previous terminal environment.

# -------------------------
# REQUIREMENTS.TXT
# -------------------------

# 1. package==version
#    Installs exactly the specified version.

# 2. package>=version
#    Allows the specified version or newer.

# 3. package<=version
#    Allows the specified version or older.

# 4. package!=version
#    Excludes the specified version.


# ============================================================
# END OF NOTES
# ============================================================
