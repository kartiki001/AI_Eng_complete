
# ============================================================
# PYTHON NOTES: CLASSES AND OBJECTS
# ============================================================

# Topics:
# 1. Classes and Objects
# 2. __init__()
# 3. Attributes
# 4. Methods
# 5. self
# 6. __str__()
# 7. __repr__()


# ============================================================
# 1. WHAT IS A CLASS?
# ============================================================

# A class is a blueprint or template used to create objects.
#
# It defines:
# - Attributes: Data or properties of an object.
# - Methods: Functions that describe what an object can do.

# Example:

class Student:
    pass

# Student is a class.
# It is currently empty because we used pass.


# ============================================================
# 2. WHAT IS AN OBJECT?
# ============================================================

# An object is an instance of a class.
#
# We create an object by calling the class name like a function.

class Student:
    pass

student1 = Student()
student2 = Student()

print(student1)
print(student2)

# Output will look similar to:
# <__main__.Student object at ...>
# <__main__.Student object at ...>

# student1 and student2 are two different objects.
# Both are created using the Student class.


# ============================================================
# 3. THE __init__() METHOD
# ============================================================

# __init__() is a special method.
#
# It is automatically called when a new object is created.
# It is commonly used to initialize an object's attributes.

class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age


student1 = Student("Aarav", 20)
student2 = Student("Riya", 21)

print(student1.name)
# Output: Aarav

print(student2.name)
# Output: Riya

print(student1.age)
# Output: 20

# Explanation:
# 1. Student("Aarav", 20) creates an object.
# 2. Python automatically calls __init__().
# 3. "Aarav" is assigned to name.
# 4. 20 is assigned to age.
# 5. The attributes are stored in that object.


# IMPORTANT:
# __init__() is called automatically.
# We normally do not call it directly.
#
# Technically, __init__() initializes an already-created object.
# Object creation itself is handled by __new__().


# ============================================================
# 4. WHAT IS self?
# ============================================================

# self refers to the current object.
#
# It allows us to access the attributes and methods
# belonging to that particular object.

class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print(self.name, self.age)


student1 = Student("Aarav", 20)
student2 = Student("Riya", 21)

student1.display()
# Output: Aarav 20

student2.display()
# Output: Riya 21

# Explanation:
#
# When we call:
# student1.display()
#
# Python internally passes student1 as the first argument.
# So self refers to student1.
#
# When we call:
# student2.display()
#
# self refers to student2.

# IMPORTANT:
# self is a convention, not a reserved keyword.
# However, always use self for the first parameter
# of a normal instance method.


# ============================================================
# 5. ATTRIBUTES IN PYTHON
# ============================================================

# Attributes are variables associated with an object or class.
#
# There are two common types:
# 1. Instance attributes
# 2. Class attributes


# -------------------------
# A. INSTANCE ATTRIBUTES
# -------------------------

# Instance attributes belong to individual objects.
# Different objects can have different values.

class Student:

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks


student1 = Student("Aarav", 90)
student2 = Student("Riya", 95)

print(student1.name)
# Output: Aarav

print(student2.name)
# Output: Riya

print(student1.marks)
# Output: 90

print(student2.marks)
# Output: 95

# self.name and self.marks are instance attributes.
# Each object has its own values.


# -------------------------
# B. CLASS ATTRIBUTES
# -------------------------

# Class attributes are shared through the class.
# They are defined directly inside the class,
# outside the instance methods.

class Student:

    school = "ABC School"

    def __init__(self, name):
        self.name = name


student1 = Student("Aarav")
student2 = Student("Riya")

print(student1.school)
# Output: ABC School

print(student2.school)
# Output: ABC School

print(Student.school)
# Output: ABC School

# school is a class attribute.
# name is an instance attribute.


# Changing a class attribute:

Student.school = "XYZ School"

print(student1.school)
# Output: XYZ School

print(student2.school)
# Output: XYZ School

# Both objects see the updated class attribute
# because neither has its own school attribute.


# IMPORTANT:
# If we assign student1.school = "New School",
# we create an instance attribute for student1.
# This does not change Student.school.


# ============================================================
# 6. ACCESSING AND MODIFYING ATTRIBUTES
# ============================================================

class Employee:

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary


employee1 = Employee("Aarav", 50000)

# Accessing attributes:
print(employee1.name)
# Output: Aarav

print(employee1.salary)
# Output: 50000

# Modifying attributes:
employee1.salary = 60000

print(employee1.salary)
# Output: 60000

# Adding a new attribute:
employee1.department = "AI Engineering"

print(employee1.department)
# Output: AI Engineering

# Deleting an attribute:
del employee1.department

# Accessing the deleted attribute would raise AttributeError.


# ============================================================
# 7. METHODS IN PYTHON
# ============================================================

# A method is a function defined inside a class.
#
# Methods usually work with an object's attributes.

class Student:

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def display(self):
        print("Name:", self.name)
        print("Marks:", self.marks)

    def is_passed(self):
        return self.marks >= 40


student1 = Student("Aarav", 85)

student1.display()

# Output:
# Name: Aarav
# Marks: 85

print(student1.is_passed())
# Output: True


# A method can also modify object attributes.

class BankAccount:

    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def show_balance(self):
        print("Balance:", self.balance)


account1 = BankAccount("Aarav", 1000)

account1.deposit(500)
account1.show_balance()

# Output:
# Balance: 1500


# ============================================================
# 8. TYPES OF METHODS
# ============================================================

# Python classes commonly use three method types:
#
# 1. Instance methods
# 2. Class methods
# 3. Static methods


# -------------------------
# A. INSTANCE METHOD
# -------------------------

# Works with an individual object.
# Takes self as its first parameter.

class Student:

    def __init__(self, name):
        self.name = name

    def greet(self):
        return f"Hello, {self.name}!"


student1 = Student("Aarav")

print(student1.greet())
# Output: Hello, Aarav!


# -------------------------
# B. CLASS METHOD
# -------------------------

# Works with the class itself.
# Uses @classmethod decorator.
# Takes cls as its first parameter.

class Student:

    school = "ABC School"

    @classmethod
    def change_school(cls, new_school):
        cls.school = new_school


Student.change_school("XYZ School")

print(Student.school)
# Output: XYZ School


# -------------------------
# C. STATIC METHOD
# -------------------------

# A static method does not automatically receive
# self or cls.
#
# It is used for a related utility function
# that does not need object or class data.

class Calculator:
    @staticmethod
    def add(a, b):
        return a + b

print(Calculator.add(10, 20))
# Output: 30

# ============================================================
# 9. THE __str__() METHOD
# ============================================================

# __str__() defines the user-friendly string representation
# of an object.
#
# It is called automatically by:
# - print(object)
# - str(object)

class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"Student: {self.name}, Age: {self.age}"


student1 = Student("Aarav", 20)

print(student1)
# Output: Student: Aarav, Age: 20

print(str(student1))
# Output: Student: Aarav, Age: 20

# IMPORTANT:
# __str__() should return a string.
# It should not use print() instead of return.


# ============================================================
# 10. THE __repr__() METHOD
# ============================================================

# __repr__() defines the developer-oriented representation
# of an object.
#
# It is mainly useful for debugging and inspecting objects.

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def __repr__(self):
        return f"Student(name={self.name!r}, age={self.age!r})"

student1 = Student("Aarav", 20)

print(repr(student1))
# Output:
# Student(name='Aarav', age=20)


# ============================================================
# 11. DIFFERENCE BETWEEN __str__() AND __repr__()
# ============================================================

class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"{self.name} is {self.age} years old"

    def __repr__(self):
        return f"Student(name={self.name!r}, age={self.age!r})"


student1 = Student("Aarav", 20)

# User-friendly representation:
print(str(student1))
# Output: Aarav is 20 years old

# Developer-friendly representation:
print(repr(student1))
# Output: Student(name='Aarav', age=20)


# IMPORTANT:
# If __str__() is not defined, Python generally falls back
# to __repr__() when converting an object to a string.
#
# If neither is defined, Python uses a default representation.


# ============================================================
# 12. USING __repr__() INSIDE LISTS
# ============================================================

# When objects are stored inside a list,
# Python uses their repr representation.

class Student:

    def __init__(self, name):
        self.name = name

    def __repr__(self):
        return f"Student(name={self.name!r})"


student1 = Student("Aarav")
student2 = Student("Riya")

students = [student1, student2]

print(students)

# Output:
# [Student(name='Aarav'), Student(name='Riya')]

# This is useful when debugging collections of objects.


# ============================================================
# 13. COMPLETE EXAMPLE: AI MODEL CLASS
# ============================================================

# Let's create a simple class representing an AI model.
# This is an educational example, not an actual ML model.

class AIModel:

    framework = "Python"

    def __init__(self, name, algorithm, accuracy):
        self.name = name
        self.algorithm = algorithm
        self.accuracy = accuracy

    def display_info(self):
        print("Model Name:", self.name)
        print("Algorithm:", self.algorithm)
        print("Accuracy:", self.accuracy)

    def is_accurate(self):
        return self.accuracy >= 90

    def update_accuracy(self, new_accuracy):
        self.accuracy = new_accuracy

    def __str__(self):
        return f"{self.name} ({self.algorithm})"

    def __repr__(self):
        return (
            f"AIModel(name={self.name!r}, "
            f"algorithm={self.algorithm!r}, "
            f"accuracy={self.accuracy!r})"
        )


model1 = AIModel("Spam Detector", "Naive Bayes", 92)
model2 = AIModel("Image Classifier", "CNN", 88)

# Access attributes:
print(model1.name)
# Output: Spam Detector

# Call methods:
model1.display_info()

# Output:
# Model Name: Spam Detector
# Algorithm: Naive Bayes
# Accuracy: 92

# Check accuracy:
print(model1.is_accurate())
# Output: True

# Modify accuracy:
model2.update_accuracy(94)

print(model2.accuracy)
# Output: 94

# User-friendly representation:
print(model1)
# Output: Spam Detector (Naive Bayes)

# Developer-friendly representation:
print(repr(model1))
# Output:
# AIModel(name='Spam Detector', algorithm='Naive Bayes', accuracy=92)


# ============================================================
# 14. COMMON MISTAKES
# ============================================================

# MISTAKE 1: Forgetting self

# Incorrect:
#
# class Student:
#     def display():
#         print("Hello")
#
# student = Student()
# student.display()
#
# This can raise a TypeError because Python passes
# the object automatically to an instance method.


# Correct:

class Student:

    def display(self):
        print("Hello")


student = Student()
student.display()
# Output: Hello


# MISTAKE 2: Forgetting self while accessing attributes

# Incorrect:
#
# class Student:
#     def __init__(self, name):
#         name = name
#
# This only assigns the local parameter to itself.
# It does not create an instance attribute.


# Correct:

class Student:

    def __init__(self, name):
        self.name = name


# MISTAKE 3: Using print instead of return in __str__()

# Incorrect:
#
# def __str__(self):
#     print(self.name)
#
# __str__() must return a string.


# Correct:

class Student:

    def __str__(self):
        return self.name


# MISTAKE 4: Forgetting parentheses when calling a method

class Student:

    def greet(self):
        return "Hello!"


student = Student()

print(student.greet())
# Output: Hello!

# student.greet refers to the method itself.
# student.greet() calls the method.


# ============================================================
# 15. QUICK REVISION
# ============================================================

# -------------------------
# CLASSES AND OBJECTS
# -------------------------

# 1. class ClassName:
#    Defines a class.
#    Arguments: ClassName is mandatory.
#    Return: Creates a class object.

#    Example:
#    class Student:
#        pass

# 2. object_name = ClassName(arguments)
#    Creates an instance of a class.
#    Arguments: Depends on the class's constructor.
#    Return: A new object (instance).

#    Example:
#    student1 = Student()


# -------------------------
# CONSTRUCTOR / INITIALIZATION
# -------------------------

# 3. def __init__(self, argument1, argument2):
#    Initializes an object's attributes.
#    self: Automatically supplied when creating an object.
#    Other arguments: Depend on the class definition.
#    Return: None.

#    Example:
#    def __init__(self, name, age):
#        self.name = name
#        self.age = age

#    Calling:
#    student = Student("Aarav", 20)


# -------------------------
# SELF
# -------------------------

# 4. self.attribute
#    Accesses or assigns an attribute of the current object.
#    Arguments: Attribute name is required.
#    Return: The attribute's value when accessed.

#    Example:
#    self.name = "Aarav"
#    print(self.name)


# -------------------------
# ATTRIBUTES
# -------------------------

# 5. self.attribute = value
#    Creates or updates an instance attribute.
#    Arguments: Attribute name and value are required.
#    Return: None.

#    Example:
#    student.name = "Riya"

# 6. ClassName.attribute
#    Accesses a class attribute.
#    Arguments: Attribute name is required.
#    Return: The attribute's value.

#    Example:
#    Student.school


# -------------------------
# METHODS
# -------------------------

# 7. def method_name(self, arguments):
#    Defines an instance method.
#    self: Automatically supplied when called through an object.
#    Other arguments: Depend on the method.
#    Return: Depends on the return statement.

#    Example:
#    def greet(self):
#        return "Hello!"

#    Calling:
#    student.greet()

# 8. @classmethod
#    Defines a class method.
#    First parameter: cls (automatically supplied).
#    Other arguments: Optional or required depending on method.
#    Return: Depends on the method.

#    Example:
#    @classmethod
#    def change_school(cls, name):
#        cls.school = name

# 9. @staticmethod
#    Defines a static method.
#    Automatic self or cls: None.
#    Other arguments: Depend on the method.
#    Return: Depends on the method.

#    Example:
#    @staticmethod
#    def add(a, b):
#        return a + b


# -------------------------
# STRING REPRESENTATION
# -------------------------

# 10. def __str__(self):
#     Defines the user-friendly string representation.
#     Arguments: self is automatically supplied.
#     Return: Must be a string.

#     Called by:
#     str(object)
#     print(object)

# 11. def __repr__(self):
#     Defines the developer-oriented representation.
#     Arguments: self is automatically supplied.
#     Return: Should be a string.

#     Called by:
#     repr(object)
#     Object inspection
#     Representations of objects inside collections


# ============================================================
# 16. IMPORTANT DIFFERENCES
# ============================================================

# CLASS vs OBJECT
#
# Class:
# Blueprint or template.
#
# Object:
# Instance created from a class.


# INSTANCE ATTRIBUTE vs CLASS ATTRIBUTE
#
# Instance attribute:
# Belongs to an individual object.
#
# Class attribute:
# Defined on the class and shared through the class
# unless an object has its own attribute with the same name.


# FUNCTION vs METHOD
#
# Function:
# Defined independently.
#
# Method:
# Function defined inside a class.


# __init__() vs __str__()
#
# __init__():
# Initializes object attributes when an object is created.
#
# __str__():
# Returns a user-friendly string representation.


# __str__() vs __repr__()
#
# __str__():
# Mainly for users.
#
# __repr__():
# Mainly for developers and debugging.


# ============================================================
# END OF NOTES
# ============================================================
