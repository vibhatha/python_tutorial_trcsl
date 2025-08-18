#!/usr/bin/env python3
"""
Comprehensive Solutions for OOP Advanced Tutorial Exercises

This file contains complete solutions to the metaclass exercises in the OOP Advanced module.
Remember to attempt the exercises yourself before checking these solutions!
"""

print("=" * 60)
print("OOP ADVANCED EXERCISES - COMPLETE SOLUTIONS")
print("=" * 60)

# =============================================================================
# EXERCISE 1: METACLASS WITH TIMESTAMP
# =============================================================================

print("\n1. METACLASS WITH TIMESTAMP")
print("-" * 40)

from datetime import datetime

class TimestampMeta(type):
    """Metaclass that automatically adds a 'created_at' attribute to all classes it creates."""
    
    def __new__(cls, name, bases, namespace):
        # Add the created_at timestamp as a class attribute
        namespace['created_at'] = datetime.now()
        print(f"Creating class '{name}' at {namespace['created_at']}")
        return super().__new__(cls, name, bases, namespace)

# Test the metaclass
class MyClass(metaclass=TimestampMeta):
    pass

class AnotherClass(metaclass=TimestampMeta):
    pass

print(f"MyClass created at: {MyClass.created_at}")
print(f"AnotherClass created at: {AnotherClass.created_at}")

# =============================================================================
# EXERCISE 2: METHOD CALL LOGGING METACLASS
# =============================================================================

print("\n2. METHOD CALL LOGGING METACLASS")
print("-" * 40)

import time
from datetime import datetime

class LoggingMeta(type):
    """Metaclass that automatically logs all method calls."""
    
    def __new__(cls, name, bases, namespace):
        # Create the class first
        new_class = super().__new__(cls, name, bases, namespace)
        
        # Then wrap all methods with logging
        for key, value in namespace.items():
            if callable(value) and not key.startswith('__'):
                # Create a wrapper function that logs the method call
                def make_logging_wrapper(method_name, method):
                    def wrapper(*args, **kwargs):
                        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                        print(f"[{timestamp}] Calling method: {method_name} with args: {args[1:]}, kwargs: {kwargs}")
                        
                        try:
                            result = method(*args, **kwargs)
                            print(f"[{timestamp}] Method {method_name} returned: {result}")
                            return result
                        except Exception as e:
                            print(f"[{timestamp}] Method {method_name} raised exception: {e}")
                            raise
                    
                    return wrapper
                
                # Replace the method with the logging wrapper
                # setattr dynamically adds/replaces the method in the class
                # This is equivalent to: new_class.key = make_logging_wrapper(key, value)
                setattr(new_class, key, make_logging_wrapper(key, value))
        
        return new_class

# Test the logging metaclass
class Calculator(metaclass=LoggingMeta):
    def add(self, a, b):
        return a + b
    
    def multiply(self, a, b):
        return a * b
    
    def divide(self, a, b):
        return a / b

print("Creating Calculator instance...")
calc = Calculator()
print("Testing method calls...")
result1 = calc.add(5, 3)
result2 = calc.multiply(4, 6)
try:
    result3 = calc.divide(10, 0)
except ZeroDivisionError:
    print("Caught division by zero error")

