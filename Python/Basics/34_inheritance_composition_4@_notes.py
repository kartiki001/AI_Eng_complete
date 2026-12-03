
# ============================================================
# PYTHON NOTES: INHERITANCE, COMPOSITION, DATACLASSES & DECORATORS
# ============================================================

# Topics:
# 1. Inheritance
# 2. Types of Inheritance
# 3. Method Overriding
# 4. super()
# 5. Composition
# 6. Inheritance vs Composition
# 7. @dataclass
# 8. @property
# 9. @classmethod
# 10. @staticmethod


# ============================================================
# 1. WHAT IS INHERITANCE?
# ============================================================

# Inheritance allows one class to acquire attributes and methods
# from another class.
#
# The class being inherited from is called:
# - Parent class
# - Base class
#
# The class that inherits is called:
# - Child class
# - Derived class
#
# WHY USE INHERITANCE?
# - Reuse existing code.
# - Avoid repeating common functionality.
# - Create relationships between related classes.


# Example:

class Animal:

    def eat(self):
        print("Animal is eating")

    def sleep(self):
        print("Animal is sleeping")


class Dog(Animal):
    pass


dog1 = Dog()

dog1.eat()
# Output: Animal is eating

dog1.sleep()
# Output: Animal is sleeping

# Explanation:
# Dog inherits from Animal.
# Therefore, Dog objects can use Animal's methods.


# ============================================================
# 2. ADDING METHODS TO A CHILD CLASS
# ============================================================

# A child class can have its own attributes and methods
# in addition to inherited methods.

class Animal:

    def eat(self):
        print("Animal is eating")


class Dog(Animal):

    def bark(self):
        print("Dog is barking")


dog1 = Dog()

dog1.eat()
# Output: Animal is eating

dog1.bark()
# Output: Dog is barking

# Dog can use:
# 1. Methods inherited from Animal.
# 2. Methods defined inside Dog.


# ============================================================
# 3. THE super() FUNCTION
# ============================================================

# super() gives access to methods from the parent class
# according to Python's method resolution order (MRO).
#
# It is commonly used to call the parent's __init__() method.

class Animal:

    def __init__(self, name):
        self.name = name

    def display(self):
        print("Name:", self.name)


class Dog(Animal):

    def __init__(self, name, breed):
        super().__init__(name)
        self.breed = breed

    def display_dog(self):
        print("Name:", self.name)
        print("Breed:", self.breed)


dog1 = Dog("Bruno", "Labrador")

dog1.display()
# Output: Name: Bruno

dog1.display_dog()
# Output:
# Name: Bruno
# Breed: Labrador

# Explanation:
# 1. Dog inherits from Animal.
# 2. Dog defines its own __init__().
# 3. super().__init__(name) calls Animal's __init__().
# 4. self.breed stores the additional child attribute.


# ============================================================
# 4. METHOD OVERRIDING
# ============================================================

# Method overriding happens when a child class defines
# a method with the same name as a method in its parent class.
#
# The child class's version is used for child objects.

class Animal:

    def sound(self):
        print("Animal makes a sound")


class Dog(Animal):

    def sound(self):
        print("Dog barks")


class Cat(Animal):

    def sound(self):
        print("Cat meows")


dog = Dog()
cat = Cat()

dog.sound()
# Output: Dog barks

cat.sound()
# Output: Cat meows

# The child classes override the parent's sound() method.


# Calling the parent implementation using super():

class Animal:

    def sound(self):
        print("Animal makes a sound")


class Dog(Animal):

    def sound(self):
        super().sound()
        print("Dog barks")


dog = Dog()
dog.sound()

# Output:
# Animal makes a sound
# Dog barks


# ============================================================
# 5. TYPES OF INHERITANCE
# ============================================================

# -------------------------
# A. SINGLE INHERITANCE
# -------------------------

# One child class inherits from one parent class.

class Vehicle:

    def start(self):
        print("Vehicle started")


class Car(Vehicle):
    pass


car = Car()
car.start()
# Output: Vehicle started


# -------------------------
# B. MULTILEVEL INHERITANCE
# -------------------------

# A class inherits from another child class.

class Animal:

    def eat(self):
        print("Eating")


class Mammal(Animal):

    def walk(self):
        print("Walking")


class Dog(Mammal):

    def bark(self):
        print("Barking")


dog = Dog()

dog.eat()
dog.walk()
dog.bark()

# Output:
# Eating
# Walking
# Barking


# -------------------------
# C. MULTIPLE INHERITANCE
# -------------------------

# One child class inherits from multiple parent classes.

class Camera:

    def take_photo(self):
        print("Taking photo")


class Phone:

    def make_call(self):
        print("Making call")


class SmartPhone(Camera, Phone):
    pass


mobile = SmartPhone()

mobile.take_photo()
# Output: Taking photo

mobile.make_call()
# Output: Making call


# -------------------------
# D. HIERARCHICAL INHERITANCE
# -------------------------

# Multiple child classes inherit from one parent class.

class Animal:

    def eat(self):
        print("Eating")


class Dog(Animal):
    pass


class Cat(Animal):
    pass


dog = Dog()
cat = Cat()

dog.eat()
cat.eat()

# Both Dog and Cat inherit eat() from Animal.


# ============================================================
# 6. METHOD RESOLUTION ORDER (MRO)
# ============================================================

# MRO determines the order in which Python searches
# classes for a method or attribute.
#
# It is especially important in multiple inheritance.

class A:

    def show(self):
        print("Class A")


class B(A):

    def show(self):
        print("Class B")


class C(A):

    def show(self):
        print("Class C")


class D(B, C):
    pass


obj = D()

obj.show()
# Output: Class B

print(D.mro())

# MRO:
# D -> B -> C -> A -> object

# Python searches for show() using this order.


# ============================================================
# 7. WHAT IS COMPOSITION?
# ============================================================

# Composition is a design technique where one class
# contains or uses objects of other classes.
#
# It represents a HAS-A relationship.
#
# Example:
# A Car HAS-A Engine.
#
# Instead of inheriting from Engine,
# Car creates or receives an Engine object.


class Engine:

    def start(self):
        print("Engine started")


class Car:

    def __init__(self):
        self.engine = Engine()

    def start_car(self):
        self.engine.start()
        print("Car is ready")


car = Car()

car.start_car()

# Output:
# Engine started
# Car is ready

# Explanation:
# 1. Engine is a separate class.
# 2. Car creates an Engine object.
# 3. Car uses the Engine's start() method.
#
# This is composition.


# ============================================================
# 8. COMPOSITION WITH DEPENDENCY INJECTION
# ============================================================

# Instead of creating an object inside a class,
# we can pass an already-created object to it.
#
# This makes the code more flexible and easier to test.

class Engine:

    def start(self):
        print("Engine started")


class Car:

    def __init__(self, engine):
        self.engine = engine

    def start_car(self):
        self.engine.start()
        print("Car is ready")


engine1 = Engine()

car1 = Car(engine1)

car1.start_car()

# Output:
# Engine started
# Car is ready

# Explanation:
# The Car class does not decide which Engine to create.
# It receives an Engine object from outside.
#
# This is called dependency injection.
#
# It is a common technique in larger software projects.


# ============================================================
# 9. INHERITANCE VS COMPOSITION
# ============================================================

# INHERITANCE:
# Represents an IS-A relationship.
#
# Example:
# Dog IS-A Animal.
#
# class Dog(Animal):
#     pass
#
# Dog inherits functionality from Animal.


# COMPOSITION:
# Represents a HAS-A relationship.
#
# Example:
# Car HAS-AN Engine.
#
# class Car:
#     def __init__(self, engine):
#         self.engine = engine
#
# Car uses an Engine object.


# WHEN TO USE INHERITANCE?
# - When there is a genuine IS-A relationship.
# - When child classes share common behavior.
# - When child classes should follow a common interface.
#
# WHEN TO USE COMPOSITION?
# - When one object needs another object to do its work.
# - When components should be replaceable.
# - When you want more flexibility.
# - When inheritance would create unnecessary dependencies.


# Example: AI MODEL SYSTEM USING COMPOSITION

class Preprocessor:

    def clean(self, data):
        print("Cleaning data...")
        return data


class Model:

    def predict(self, data):
        print("Making predictions...")
        return [1, 0, 1]


class AIApplication:

    def __init__(self, preprocessor, model):
        self.preprocessor = preprocessor
        self.model = model

    def run(self, data):
        cleaned_data = self.preprocessor.clean(data)
        predictions = self.model.predict(cleaned_data)
        return predictions


preprocessor = Preprocessor()
model = Model()

app = AIApplication(preprocessor, model)

result = app.run([10, 20, 30])

print(result)
# Output:
# Cleaning data...
# Making predictions...
# [1, 0, 1]

# AIApplication HAS-A Preprocessor.
# AIApplication HAS-A Model.
#
# Composition allows us to replace either component
# without changing the overall application design.


# ============================================================
# 10. WHAT IS @dataclass?
# ============================================================

# @dataclass is a decorator from Python's dataclasses module.
#
# It automatically generates commonly needed methods
# for classes that mainly store data.
#
# Common generated methods include:
# - __init__()
# - __repr__()
# - __eq__()
#
# It reduces repetitive code.


# WITHOUT @dataclass:

class Student:

    def __init__(self, name, age, marks):
        self.name = name
        self.age = age
        self.marks = marks

    def __repr__(self):
        return (
            f"Student(name={self.name!r}, "
            f"age={self.age!r}, marks={self.marks!r})"
        )


student1 = Student("Aarav", 20, 90)

print(student1)
# Output:
# Student(name='Aarav', age=20, marks=90)


# WITH @dataclass:

from dataclasses import dataclass


@dataclass
class Student:

    name: str
    age: int
    marks: float


student1 = Student("Aarav", 20, 90)

print(student1)
# Output:
# Student(name='Aarav', age=20, marks=90)

# Explanation:
# 1. @dataclass decorates the Student class.
# 2. Type annotations describe the expected data types.
# 3. Python automatically generates __init__().
# 4. Python automatically generates __repr__().
# 5. Python automatically generates __eq__() by default.


# ============================================================
# 11. TYPE ANNOTATIONS IN DATACLASSES
# ============================================================

# Type annotations indicate the expected type of an attribute.
#
# They improve readability and help tools understand the code.
# Python does not automatically enforce these types at runtime.

@dataclass
class Product:

    name: str
    price: float
    quantity: int
    available: bool


product1 = Product("Laptop", 65000.0, 5, True)

print(product1)

# Output:
# Product(name='Laptop', price=65000.0, quantity=5, available=True)


# ============================================================
# 12. DEFAULT VALUES IN DATACLASSES
# ============================================================

# We can assign default values to attributes.

@dataclass
class Student:

    name: str
    age: int
    country: str = "India"


student1 = Student("Aarav", 20)
student2 = Student("Riya", 21, "Canada")

print(student1)
# Output:
# Student(name='Aarav', age=20, country='India')

print(student2)
# Output:
# Student(name='Riya', age=21, country='Canada')


# IMPORTANT:
# Required fields should generally appear before
# fields that have default values.


# ============================================================
# 13. MUTABLE DEFAULT VALUES IN DATACLASSES
# ============================================================

# Be careful when using mutable values such as lists and dictionaries.
#
# Use field(default_factory=...) to create a separate
# mutable value for every object.

from dataclasses import dataclass, field


@dataclass
class Student:

    name: str
    subjects: list = field(default_factory=list)


student1 = Student("Aarav")
student2 = Student("Riya")

student1.subjects.append("Python")

print(student1.subjects)
# Output: ['Python']

print(student2.subjects)
# Output: []

# Explanation:
# default_factory=list creates a new list
# whenever a new Student object is created.
#
# Each student gets a separate list.


# ============================================================
# 14. CUSTOMIZING @dataclass
# ============================================================

# @dataclass supports several optional arguments.

@dataclass(
    repr=True,
    eq=True,
    frozen=False,
    order=False
)
class Product:

    name: str
    price: float


product1 = Product("Laptop", 50000)
product2 = Product("Laptop", 50000)

print(product1 == product2)
# Output: True

# Explanation:
#
# repr=True:
# Generates __repr__().
#
# eq=True:
# Generates __eq__() to compare objects by their fields.
#
# frozen=False:
# Objects can be modified.
#
# order=False:
# Does not generate ordering methods such as < and >.


# Frozen dataclass:

@dataclass(frozen=True)
class Coordinates:

    x: float
    y: float


point = Coordinates(10, 20)

print(point.x)
# Output: 10

# point.x = 30
# This would raise FrozenInstanceError.
#
# frozen=True prevents normal attribute reassignment.


# ============================================================
# 15. WHAT IS @property?
# ============================================================

# @property allows us to access a method like an attribute.
#
# It is useful when we want to:
# - Calculate a value when it is accessed.
# - Validate data.
# - Control access to an attribute.
# - Hide internal implementation details.


# WITHOUT @property:

class Circle:

    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius ** 2


circle = Circle(5)

print(circle.area())
# Output: 78.5

# Here, we need parentheses because area is a method.


# WITH @property:

class Circle:

    def __init__(self, radius):
        self.radius = radius

    @property
    def area(self):
        return 3.14 * self.radius ** 2


circle = Circle(5)

print(circle.area)
# Output: 78.5

# Explanation:
# @property lets us access area without parentheses.
# It looks like an attribute but calculates its value
# using a method.


# ============================================================
# 16. @property WITH A SETTER
# ============================================================

# A property setter allows us to control
# how an attribute is modified.
#
# Use @property_name.setter.

class Product:

    def __init__(self, price):
        self.price = price

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if value < 0:
            raise ValueError("Price cannot be negative")

        self._price = value


product = Product(1000)

print(product.price)
# Output: 1000

product.price = 1500

print(product.price)
# Output: 1500

# product.price = -500
# This would raise ValueError.


# Explanation:
# 1. @property defines the getter.
# 2. @price.setter defines the setter.
# 3. self._price stores the actual value.
# 4. The setter validates the value before storing it.
#
# A leading underscore is a convention indicating
# that _price is intended for internal use.
# It does not make the attribute truly private.


# ============================================================
# 17. @property WITH A DELETER
# ============================================================

# A property can also have a deleter.
# It controls what happens when del is used.

class Student:

    def __init__(self, name):
        self._name = name

    @property
    def name(self):
        return self._name

    @name.deleter
    def name(self):
        print("Deleting student name")
        del self._name


student = Student("Aarav")

print(student.name)
# Output: Aarav

del student.name
# Output: Deleting student name


# ============================================================
# 18. WHAT IS @classmethod?
# ============================================================

# A class method belongs to the class rather than
# an individual object's specific data.
#
# It uses the @classmethod decorator.
#
# The first parameter is conventionally called cls.
# cls refers to the class itself.

class Student:

    school = "ABC School"

    @classmethod
    def change_school(cls, new_school):
        cls.school = new_school


Student.change_school("XYZ School")

print(Student.school)
# Output: XYZ School

# Explanation:
# 1. @classmethod creates a class method.
# 2. cls refers to Student.
# 3. cls.school updates the class attribute.
#
# Class methods can be called using the class name
# or an instance.


# ============================================================
# 19. @classmethod AS AN ALTERNATIVE CONSTRUCTOR
# ============================================================

# A class method can create objects in different ways.
#
# This is often called an alternative constructor.

class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    @classmethod
    def from_string(cls, student_data):
        name, age = student_data.split(",")
        return cls(name, int(age))


student1 = Student("Aarav", 20)

student2 = Student.from_string("Riya,21")

print(student1.name)
# Output: Aarav

print(student2.name)
# Output: Riya

print(student2.age)
# Output: 21

# Explanation:
# 1. from_string() receives a string.
# 2. It separates the name and age.
# 3. cls(...) creates and returns a new Student object.
#
# This is useful when data comes from CSV files,
# text files, APIs, or databases.


# ============================================================
# 20. WHAT IS @staticmethod?
# ============================================================

# A static method belongs to a class's namespace.
#
# It does not automatically receive:
# - self
# - cls
#
# It is useful for utility functions related to a class
# that do not need object-specific or class-specific data.

class Calculator:

    @staticmethod
    def add(a, b):
        return a + b

    @staticmethod
    def multiply(a, b):
        return a * b


print(Calculator.add(10, 20))
# Output: 30

print(Calculator.multiply(5, 4))
# Output: 20

# Explanation:
# 1. @staticmethod marks a method as static.
# 2. No self or cls parameter is needed.
# 3. The method receives only the arguments we provide.


# ============================================================
# 21. @classmethod VS @staticmethod VS INSTANCE METHOD
# ============================================================

class Employee:

    company = "OpenAI"

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    # Instance method
    def display(self):
        return f"{self.name}: {self.salary}"

    # Class method
    @classmethod
    def change_company(cls, new_company):
        cls.company = new_company

    # Static method
    @staticmethod
    def is_valid_salary(salary):
        return salary >= 0


employee1 = Employee("Aarav", 50000)

print(employee1.display())
# Output: Aarav: 50000

Employee.change_company("Example AI")

print(Employee.company)
# Output: Example AI

print(Employee.is_valid_salary(50000))
# Output: True


# KEY DIFFERENCE:
#
# Instance method:
# Uses self.
# Works with individual object data.
#
# Class method:
# Uses cls.
# Works with class-level data.
#
# Static method:
# Uses neither self nor cls automatically.
# Works as a related utility function.


# ============================================================
# 22. COMPLETE AI ENGINEERING EXAMPLE
# ============================================================

# Let's create a simple configuration class
# for an AI model.

from dataclasses import dataclass, field


@dataclass
class ModelConfig:

    model_name: str
    learning_rate: float
    epochs: int
    tags: list = field(default_factory=list)

    @property
    def is_valid(self):
        return (
            self.learning_rate > 0
            and self.epochs > 0
        )

    @classmethod
    def default_config(cls):
        return cls(
            model_name="Neural Network",
            learning_rate=0.001,
            epochs=10
        )

    @staticmethod
    def validate_learning_rate(rate):
        return 0 < rate < 1

    def display(self):
        print("Model:", self.model_name)
        print("Learning Rate:", self.learning_rate)
        print("Epochs:", self.epochs)
        print("Tags:", self.tags)


config = ModelConfig.default_config()

config.tags.append("classification")

config.display()

# Output:
# Model: Neural Network
# Learning Rate: 0.001
# Epochs: 10
# Tags: ['classification']

print(config.is_valid)
# Output: True

print(ModelConfig.validate_learning_rate(0.001))
# Output: True

# Concepts used:
# @dataclass:
# Automatically creates common methods.
#
# field(default_factory=list):
# Creates a separate list for each object.
#
# @property:
# Provides a calculated validation result.
#
# @classmethod:
# Creates a default configuration.
#
# @staticmethod:
# Validates a learning rate without using object data.


# ============================================================
# 23. COMMON MISTAKES
# ============================================================

# MISTAKE 1: Forgetting super()

# If a child class defines its own __init__(),
# the parent's __init__() is not automatically called.

# Correct approach when parent initialization is needed:

class Parent:

    def __init__(self, name):
        self.name = name


class Child(Parent):

    def __init__(self, name, age):
        super().__init__(name)
        self.age = age


child = Child("Aarav", 20)

print(child.name)
# Output: Aarav


# MISTAKE 2: Using a mutable dataclass default directly

# Avoid:
#
# @dataclass
# class Student:
#     subjects: list = []
#
# Use:
#
# subjects: list = field(default_factory=list)


# MISTAKE 3: Forgetting parentheses with normal methods

class Calculator:

    def add(self, a, b):
        return a + b


calculator = Calculator()

print(calculator.add(2, 3))
# Output: 5

# calculator.add(2, 3) calls the method.
# calculator.add refers to the method itself.


# MISTAKE 4: Using @staticmethod when class data is needed

# A static method does not automatically receive cls.
# If a method needs to access class attributes through
# the class, consider using @classmethod instead.


# MISTAKE 5: Infinite recursion inside a property

# Incorrect:
#
# @property
# def price(self):
#     return self.price
#
# This calls the same property again and again.
#
# Correct:
#
# @property
# def price(self):
#     return self._price


# ============================================================
# 24. QUICK REVISION
# ============================================================

# -------------------------
# INHERITANCE
# -------------------------

# 1. class Child(Parent):
#    Creates a child class that inherits from Parent.
#    Arguments: Parent class is required.
#    Return: Creates a new class.

#    Example:
#    class Dog(Animal):
#        pass


# 2. super()
#    Gives access to the next class in the MRO.
#    Arguments: Usually none are required.
#    Return: A proxy object.

#    Example:
#    super().__init__(name)
#    super().display()


# 3. Method overriding
#    A child class defines a method with the same name
#    as a method in its parent.
#    Arguments: Depends on the method.
#    Return: Depends on the method.


# 4. ClassName.mro()
#    Displays the method resolution order.
#    Arguments: None.
#    Return: A list of classes in the MRO.

#    Example:
#    Dog.mro()


# -------------------------
# COMPOSITION
# -------------------------

# 5. self.object = other_object
#    Stores another object inside the current object.
#    Arguments: The object to store.
#    Return: None.

#    Example:
#    self.engine = engine

#    Represents a HAS-A relationship.


# -------------------------
# @dataclass
# -------------------------

# 6. @dataclass
#    Automatically generates common methods.
#    Arguments: Optional configuration arguments.
#    Return: A decorated class.

#    Example:
#    @dataclass
#    class Student:
#        name: str
#        age: int

#    Common generated methods:
#    __init__()
#    __repr__()
#    __eq__()


# 7. field(default_factory=list)
#    Creates a separate list for each object.
#    Arguments: default_factory is required.
#    Return: A dataclass Field object.

#    Example:
#    subjects: list = field(default_factory=list)


# 8. @dataclass(frozen=True)
#    Creates a dataclass that prevents normal
#    attribute reassignment.
#    Arguments: frozen=True.
#    Return: A decorated class.


# -------------------------
# @property
# -------------------------

# 9. @property
#    Converts a method into a property.
#    Arguments: None.
#    Return: A property object.

#    Example:
#    @property
#    def area(self):
#        return self.radius ** 2

#    Access:
#    object.area
#
#    No parentheses are needed.


# 10. @property_name.setter
#     Defines a setter for a property.
#     Arguments: The new value is passed to the setter.
#     Return: Usually None.

#     Example:
#     @price.setter
#     def price(self, value):
#         self._price = value


# 11. @property_name.deleter
#     Defines a deleter for a property.
#     Arguments: self is automatically supplied.
#     Return: Usually None.

#     Example:
#     @name.deleter
#     def name(self):
#         del self._name


# -------------------------
# @classmethod
# -------------------------

# 12. @classmethod
#     Defines a class method.
#     Arguments: cls is automatically supplied.
#     Return: A classmethod descriptor.

#     Example:
#     @classmethod
#     def change_name(cls, name):
#         cls.name = name

#     Calling:
#     ClassName.change_name("New Name")


# -------------------------
# @staticmethod
# -------------------------

# 13. @staticmethod
#     Defines a static method.
#     Arguments: No automatic self or cls.
#     Return: A staticmethod descriptor.

#     Example:
#     @staticmethod
#     def add(a, b):
#         return a + b

#     Calling:
#     ClassName.add(10, 20)


# ============================================================
# 25. IMPORTANT DIFFERENCES
# ============================================================

# INHERITANCE vs COMPOSITION
#
# Inheritance:
# IS-A relationship.
# Example: Dog IS-A Animal.
#
# Composition:
# HAS-A relationship.
# Example: Car HAS-AN Engine.


# INSTANCE METHOD vs CLASS METHOD vs STATIC METHOD
#
# Instance method:
# First parameter: self
# Accesses object data.
#
# Class method:
# First parameter: cls
# Accesses class data.
#
# Static method:
# No automatic first parameter.
# Utility function related to the class.


# @property vs NORMAL METHOD
#
# @property:
# Accessed like an attribute.
# object.value
#
# Normal method:
# Called using parentheses.
# object.calculate()


# @dataclass vs NORMAL CLASS
#
# @dataclass:
# Automatically generates common methods.
# Useful for classes that mainly store data.
#
# Normal class:
# We write the methods ourselves.
# Useful when custom initialization or behavior is needed.


# ============================================================
# END OF NOTES
# ============================================================
