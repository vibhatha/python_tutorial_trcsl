#!/usr/bin/env python3
"""
Metaclasses Tutorial - Understanding Python's Class Creation Process

This tutorial covers:
1. How Python creates classes
2. The type metaclass
3. Custom metaclasses
4. Practical applications
"""

# =============================================================================
# 1. UNDERSTANDING CLASS CREATION
# =============================================================================

# Traditional class definition
class SimpleClass:
    pass

# This is equivalent to:
SimpleClass2 = type('SimpleClass2', (), {})

# The type() function with parameters:
# type(name, bases, namespace)
# - name: string name of the class
# - bases: tuple of parent classes
# - namespace: dictionary of class attributes and methods

# =============================================================================
# 2. THE TYPE METACLASS
# =============================================================================

# Everything in Python is an object, including classes
# All classes are instances of 'type'

# =============================================================================
# 3. CUSTOM METACLASSES
# =============================================================================

class MetaLogger(type):
    """A metaclass that logs when classes are created"""
    
    def __new__(cls, name, bases, namespace):
        # Create the class using the parent metaclass
        return super().__new__(cls, name, bases, namespace)

# Using our custom metaclass
class LoggedClass(metaclass=MetaLogger):
    x = 10
    
    def method(self):
        pass

# =============================================================================
# 4. PRACTICAL METACLASS EXAMPLES
# =============================================================================

# Example 1: Singleton Pattern
class Singleton(type):
    """Metaclass that ensures only one instance of a class exists"""
    
    _instances = {}
    
    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            cls._instances[cls] = super().__call__(*args, **kwargs)
        return cls._instances[cls]

# Why Singleton Pattern?
# ====================
# 1. **Resource Management**: Database connections, file handles, network connections
#    - Expensive to create multiple instances
#    - Need to share the same connection across the application
#    - Prevents resource exhaustion
#
# 2. **Configuration Management**: Settings, configuration objects
#    - Ensure all parts of the application use the same settings
#    - Prevent configuration conflicts
#    - Centralized configuration updates
#
# 3. **Caching**: Cache managers, memory pools
#    - Share cache across multiple components
#    - Avoid duplicate cache instances
#    - Consistent cache state
#
# 4. **Logging**: Logger instances
#    - Single logging configuration
#    - Consistent log format and destination
#    - Avoid multiple log files
#
# 5. **State Management**: Application state, session managers
#    - Maintain consistent application state
#    - Prevent state synchronization issues
#    - Global state access

class Database(metaclass=Singleton):
    """Database connection manager - only one connection should exist"""
    
    def __init__(self, connection_string):
        self.connection_string = connection_string
        self.is_connected = False
        print(f"Creating database connection to: {connection_string}")
    
    def connect(self):
        if not self.is_connected:
            self.is_connected = True
            print(f"Connected to database: {self.connection_string}")
        return self
    
    def disconnect(self):
        if self.is_connected:
            self.is_connected = False
            print(f"Disconnected from database: {self.connection_string}")
    
    def execute_query(self, query):
        if not self.is_connected:
            raise RuntimeError("Database not connected")
        print(f"Executing: {query}")
        return f"Result of: {query}"

# Example usage demonstrating singleton behavior
def demonstrate_singleton():
    print("=== Singleton Pattern Demonstration ===")
    
    # Create first instance
    db1 = Database("postgresql://localhost:5432/mydb")
    db1.connect()
    
    # Create second instance - should be the same object
    db2 = Database("different_connection_string")  # This will be ignored
    print(f"db1 is db2: {db1 is db2}")  # True - same object
    
    # Both instances share the same state
    db2.execute_query("SELECT * FROM users")
    print(f"db1 connection string: {db1.connection_string}")
    print(f"db2 connection string: {db2.connection_string}")  # Same as db1
    
    # Disconnect affects both references
    db1.disconnect()
    print(f"db2 is connected: {db2.is_connected}")  # False



# =============================================================================
# 5. ABSTRACT BASE CLASSES (ABC) WITH METACLASSES
# =============================================================================

from abc import ABC, abstractmethod

# ABC uses metaclasses internally - ABCMeta is the metaclass
# ABC = Abstract Base Class

# Example 1: Basic ABC Usage
class Shape(ABC):
    """Abstract base class for geometric shapes"""
    
    @abstractmethod
    def area(self):
        """Calculate the area of the shape"""
        pass
    
    @abstractmethod
    def perimeter(self):
        """Calculate the perimeter of the shape"""
        pass
    
    def describe(self):
        """Non-abstract method that can be inherited"""
        return f"{self.__class__.__name__} with area {self.area():.2f}"

# Concrete implementations
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    
    def area(self):
        import math
        return math.pi * self.radius ** 2
    
    def perimeter(self):
        import math
        return 2 * math.pi * self.radius

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def area(self):
        return self.width * self.height
    
    def perimeter(self):
        return 2 * (self.width + self.height)

# Example 2: ABC with Properties
class Animal(ABC):
    """Abstract base class for animals"""
    
    @property
    @abstractmethod
    def species(self):
        """Species of the animal"""
        pass
    
    @property
    @abstractmethod
    def sound(self):
        """Sound the animal makes"""
        pass
    
    def make_sound(self):
        """Concrete method using abstract property"""
        return f"The {self.species} says: {self.sound}"

class Dog(Animal):
    @property
    def species(self):
        return "Dog"
    
    @property
    def sound(self):
        return "Woof!"

class Cat(Animal):
    @property
    def species(self):
        return "Cat"
    
    @property
    def sound(self):
        return "Meow!"

# Example 3: ABC with Static Methods
class MathOperation(ABC):
    """Abstract base class for mathematical operations"""
    
    @staticmethod
    @abstractmethod
    def calculate(a, b):
        """Perform the mathematical operation"""
        pass
    
    @staticmethod
    def validate_inputs(a, b):
        """Validate that inputs are numbers (concrete method)"""
        if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
            raise TypeError("Inputs must be numbers")
        return True

class Addition(MathOperation):
    @staticmethod
    def calculate(a, b):
        MathOperation.validate_inputs(a, b)
        return a + b

class Multiplication(MathOperation):
    @staticmethod
    def calculate(a, b):
        MathOperation.validate_inputs(a, b)
        return a * b

# Example usage demonstrating ABC behavior
def demonstrate_abc():
    print("=== Abstract Base Classes Demonstration ===")
    
    # Test Shape ABC
    print("\n1. Shape ABC Examples:")
    circle = Circle(5)
    rectangle = Rectangle(4, 6)
    
    print(f"Circle area: {circle.area():.2f}")
    print(f"Circle perimeter: {circle.perimeter():.2f}")
    print(f"Circle description: {circle.describe()}")
    
    print(f"Rectangle area: {rectangle.area()}")
    print(f"Rectangle perimeter: {rectangle.perimeter()}")
    print(f"Rectangle description: {rectangle.describe()}")
    
    # Test Animal ABC with properties
    print("\n2. Animal ABC Examples:")
    dog = Dog()
    cat = Cat()
    
    print(f"Dog sound: {dog.make_sound()}")
    print(f"Cat sound: {cat.make_sound()}")
    
    # Test MathOperation ABC with static methods
    print("\n3. MathOperation ABC Examples:")
    result1 = Addition.calculate(10, 5)
    result2 = Multiplication.calculate(6, 7)
    
    print(f"Addition: 10 + 5 = {result1}")
    print(f"Multiplication: 6 * 7 = {result2}")

    # Test Validation failing case 
    print("\n4. Validation failing case:")
    try:
        Addition.calculate("10", 5)
    except TypeError as e:
        print(f"Validation failed: {e}")
    
    # Demonstrate that you cannot instantiate abstract classes
    print("\n4. Abstract Class Instantiation Test:")
    try:
        # This should fail - Shape is abstract
        shape = Shape()
    except TypeError as e:
        print(f"Cannot instantiate Shape: {e}")
    
    try:
        # This should fail - Animal is abstract
        animal = Animal()
    except TypeError as e:
        print(f"Cannot instantiate Animal: {e}")
    
    try:
        # This should fail - MathOperation is abstract
        math_op = MathOperation()
    except TypeError as e:
        print(f"Cannot instantiate MathOperation: {e}")


# Run demonstrations
demonstrate_singleton()
print("\n" + "="*50 + "\n")
demonstrate_abc()

# =============================================================================
# 6. METACLASS BEST PRACTICES
# =============================================================================

# ✓ Use metaclasses sparingly - they can make code hard to understand
# ✓ Document your metaclasses thoroughly
# ✓ Consider if a simpler solution (decorators, descriptors) would work
# ✓ Test metaclasses thoroughly as they affect class creation
# ✓ Be aware of the metaclass inheritance chain

# =============================================================================
# 7. COMMON METACLASS PATTERNS
# =============================================================================

# 1. **Singleton Pattern**: Ensure single instance
# 2. **Logging Pattern**: Log class creation and usage
# 3. **Interface Pattern**: Define abstract interfaces (ABC)

# =============================================================================
# 8. EXERCISES
# =============================================================================

# Exercise 1: Create a metaclass that automatically adds a timestamp
#             to each class created with it.
#
# Exercise 2: Create a metaclass that logs method calls automatically.
#
# Check the exercises.py file for detailed problem statements and
# solutions/01_oop_advanced/04_comprehensive_solutions.py for complete implementations.

# =============================================================================
# 9. SUMMARY
# =============================================================================

# ✓ Metaclasses control how classes are created
# ✓ The type() function is the default metaclass
# ✓ Custom metaclasses can add behavior to class creation
# ✓ ABC uses metaclasses internally for abstract method enforcement
# ✓ Use metaclasses for advanced class manipulation
# ✓ Consider simpler alternatives when possible
