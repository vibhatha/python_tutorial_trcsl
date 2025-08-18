#!/usr/bin/env python3
"""
Advanced Inheritance Tutorial - Multiple Inheritance, MRO, and Composition

This tutorial covers:
1. Multiple inheritance and the diamond problem
2. Method Resolution Order (MRO)
3. Using super() effectively
4. Abstract base classes and mixins
5. Composition over inheritance
"""

# =============================================================================
# 1. MULTIPLE INHERITANCE BASICS
# =============================================================================

class Animal:
    def __init__(self, name):
        self.name = name
    
    def speak(self):
        return f"{self.name} makes a sound"
    
    def move(self):
        return f"{self.name} moves"

class Flyable:
    def fly(self):
        return f"{self.name} is flying"
    
    def move(self):
        return f"{self.name} flies through the air"

class Swimmable:
    def swim(self):
        return f"{self.name} is swimming"
    
    def move(self):
        return f"{self.name} swims through water"

# Multiple inheritance
class Duck(Animal, Flyable, Swimmable):
    def speak(self):
        return f"{self.name} says quack!"

# Create a duck
duck = Duck("Donald")

print("duck.speak()", duck.speak())
print("duck.move()", duck.move())
print("duck.fly()", duck.fly())
print("duck.swim()", duck.swim())

# =============================================================================
# HOW METHOD RESOLUTION WORKS
# =============================================================================

# When you call duck.move(), Python follows the Method Resolution Order (MRO)
# to determine which move() method to call.

# The MRO shows the order Python searches for methods:
# 1. Duck (the class itself)
# 2. Animal (first parent)
# 3. Flyable (second parent) 
# 4. Swimmable (third parent)
# 5. object (base class)

print(f"Duck MRO: {Duck.__mro__}")

# How duck.move() is resolved:
# 1. Python first looks in Duck class for move() method
#    - Duck doesn't have a move() method
# 2. Python looks in Animal class (first in MRO)
#    - Animal has move(): 'Donald moves'
# 3. Python calls Animal.move() and stops searching

# Let's verify this by checking each class
print(f"\nDuck has move method: {hasattr(Duck, 'move')}")
print(f"Animal has move method: {hasattr(Animal, 'move')}")
print(f"Flyable has move method: {hasattr(Flyable, 'move')}")
print(f"Swimmable has move method: {hasattr(Swimmable, 'move')}")

# We can also see what would happen if we change the inheritance order
class Duck2(Swimmable, Flyable, Animal):
    def speak(self):
        return f"{self.name} says quack!"

duck2 = Duck2("Daffy")
print(f"\nDuck2 MRO: {Duck2.__mro__}")
print(f"duck2.move(): {duck2.move()}")  # This will call Swimmable.move()

# =============================================================================
# 2. METHOD RESOLUTION ORDER (MRO) (Optional)
# =============================================================================

# The MRO determines which method is called when there are conflicts
# Python uses the C3 Linearization algorithm to compute MRO

# Let's see what happens with method conflicts
class A:
    def method(self):
        return "A.method()"

class B(A):
    def method(self):
        return "B.method()"

class C(A):
    def method(self):
        return "C.method()"

class D(B, C):
    pass

d = D()

# =============================================================================
# 3. THE DIAMOND PROBLEM (Optional)
# =============================================================================

# The diamond problem occurs when a class inherits from two classes
# that have a common ancestor, creating a diamond-shaped inheritance hierarchy

class Base:
    def __init__(self):
        print("Base.__init__")
    
    def method(self):
        return "Base.method()"

class Left(Base):
    def __init__(self):
        print("Left.__init__")
        super().__init__()
    
    def method(self):
        return "Left.method()"

class Right(Base):
    def __init__(self):
        print("Right.__init__")
        super().__init__()
    
    def method(self):
        return "Right.method()"

class Diamond(Left, Right):
    def __init__(self):
        print("Diamond.__init__")
        super().__init__()

# =============================================================================
# 4. USING SUPER() EFFECTIVELY
# =============================================================================

# super() is the preferred way to call parent class methods
# It respects the MRO and avoids hardcoding parent class names

class Parent:
    def __init__(self, name):
        self.name = name
    
    def greet(self):
        return f"Hello from {self.name}"

class Child(Parent):
    def __init__(self, name, age):
        # Call parent's __init__ using super()
        super().__init__(name)
        self.age = age
    
    def greet(self):
        # Call parent's greet method and extend it
        parent_greeting = super().greet()
        return f"{parent_greeting}, I am {self.age} years old"

# =============================================================================
# 5. ABSTRACT BASE CLASSES
# =============================================================================

from abc import ABC, abstractmethod

class Shape(ABC):
    """Abstract base class for shapes"""
    
    def __init__(self, color):
        self.color = color
    
    @abstractmethod
    def area(self):
        """Calculate the area of the shape"""
        pass
    
    @abstractmethod
    def perimeter(self):
        """Calculate the perimeter of the shape"""
        pass
    
    def describe(self):
        return f"A {self.color} shape with area {self.area():.2f}"

class Circle(Shape):
    def __init__(self, color, radius):
        super().__init__(color)
        self.radius = radius
    
    def area(self):
        import math
        return math.pi * self.radius ** 2
    
    def perimeter(self):
        import math
        return 2 * math.pi * self.radius

class Rectangle(Shape):
    def __init__(self, color, width, height):
        super().__init__(color)
        self.width = width
        self.height = height
    
    def area(self):
        return self.width * self.height
    
    def perimeter(self):
        return 2 * (self.width + self.height)

# =============================================================================
# 6. MIXINS
# =============================================================================

# Mixins are classes designed to be inherited from, not instantiated
# They provide functionality to other classes

class SerializableMixin:
    """Mixin for serialization functionality"""
    
    def to_dict(self):
        """Convert object to dictionary"""
        return {
            key: value for key, value in self.__dict__.items()
            if not key.startswith('_')
        }
    
    def to_json(self):
        """Convert object to JSON string"""
        import json
        return json.dumps(self.to_dict())

class LoggableMixin:
    """Mixin for logging functionality"""
    
    def log(self, message):
        """Log a message with object information"""
        print(f"[{self.__class__.__name__}] {message}")

# Using mixins
class User(SerializableMixin, LoggableMixin):
    def __init__(self, name, email):
        self.name = name
        self.email = email
    
    def greet(self):
        self.log(f"User {self.name} greeted")
        return f"Hello, I'm {self.name}"

# =============================================================================
# 7. COMPOSITION OVER INHERITANCE
# =============================================================================

# Sometimes composition (has-a) is better than inheritance (is-a)

class Engine:
    def start(self):
        return "Engine started"
    
    def stop(self):
        return "Engine stopped"

class Wheels:
    def rotate(self):
        return "Wheels rotating"

class Car:
    def __init__(self):
        # Composition: Car has an engine and wheels
        self.engine = Engine()
        self.wheels = Wheels()
    
    def drive(self):
        return f"{self.engine.start()}, {self.wheels.rotate()}"

# =============================================================================
# 8. BEST PRACTICES
# =============================================================================

# ✓ Use multiple inheritance sparingly
# ✓ Always use super() to call parent methods
# ✓ Understand the MRO for your inheritance hierarchy
# ✓ Prefer composition over inheritance when possible
# ✓ Use mixins for reusable functionality
# ✓ Use abstract base classes to define interfaces
# ✓ Keep inheritance hierarchies shallow

# =============================================================================
# 9. EXERCISES
# =============================================================================

# Exercise 1: Create a class hierarchy for different types of vehicles
#             (car, motorcycle, boat) with appropriate mixins.
#
# Exercise 2: Implement a logging mixin that tracks method calls
#             and their execution time.
#
# Exercise 3: Solve the diamond problem using super() correctly
#             to ensure Base.__init__ is called only once.
#
# Check the exercises.py file for detailed problem statements and
# solutions.py for complete implementations.

# =============================================================================
# 10. SUMMARY
# =============================================================================

# ✓ Multiple inheritance allows classes to inherit from multiple parents
# ✓ MRO determines the order of method resolution
# ✓ super() respects MRO and is the preferred way to call parent methods
# ✓ Abstract base classes define interfaces that subclasses must implement
# ✓ Mixins provide reusable functionality through inheritance
# ✓ Composition can be a better alternative to inheritance
