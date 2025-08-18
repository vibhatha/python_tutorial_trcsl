# Solutions: Magic Methods and Python Internals

## 📚 Solutions Overview

This folder contains complete solutions to all exercises in the Magic Methods tutorial module. The exercises cover practical implementations of Python's magic methods across different use cases.

## ⚠️ Important Note

**Only check these solutions after attempting the exercises yourself!** 
The learning process is most effective when you:
1. Read the problem carefully
2. Think through the solution
3. Implement your own code
4. Test and debug
5. Then compare with these solutions

## 🎯 Exercise Topics Covered

### 1. CustomString Class
**File**: `exercises.py` - Exercise 1
**Magic Methods**: `__init__`, `__str__`, `__repr__`, `__len__`, `__getitem__`, `__setitem__`, `__add__`, `__mul__`, `__eq__`, `__lt__`, `__contains__`

**Learning Objective**: Create a string-like object that behaves like Python's built-in string type, demonstrating container and sequence operations.

### 2. PerformanceMonitor Context Manager
**File**: `exercises.py` - Exercise 2
**Magic Methods**: `__enter__`, `__exit__`

**Learning Objective**: Implement a context manager for performance monitoring, understanding resource management and exception handling.

### 3. SmartDict with Default Values
**File**: `exercises.py` - Exercise 3
**Magic Methods**: `__getitem__`, `__setitem__`, `__delitem__`, `__getattr__`, `__setattr__`, `__delattr__`, `__len__`, `__contains__`, `__iter__`, `__eq__`, `__str__`, `__repr__`

**Learning Objective**: Create a dictionary-like object with smart default values and attribute access patterns.

### 4. Mathematical Fraction Class
**File**: `exercises.py` - Exercise 4
**Magic Methods**: `__init__`, `__str__`, `__repr__`, `__add__`, `__sub__`, `__mul__`, `__truediv__`, `__floordiv__`, `__eq__`, `__lt__`, `__le__`, `__gt__`, `__ge__`, `__neg__`, `__pos__`, `__abs__`

**Learning Objective**: Implement a complete mathematical object with full operator overloading support.

### 5. DynamicObject with Dynamic Attributes
**File**: `exercises.py` - Exercise 5
**Magic Methods**: `__getattr__`, `__setattr__`, `__delattr__`, `__getattribute__`

**Learning Objective**: Create an object that allows dynamic attribute creation and access, demonstrating how to control attribute access patterns.

### 6. Callable Configuration Object
**File**: `exercises.py` - Exercise 6
**Magic Methods**: `__call__`, `__getitem__`, `__setitem__`, `__getattr__`, `__setattr__`, `__contains__`, `__len__`, `__iter__`

**Learning Objective**: Build a configuration object that can be accessed as both a function and a dictionary/object.

## 📁 Solutions Structure

- `exercises.py` - Complete exercise definitions with TODO sections
- `solutions.py` - Complete implementations of all exercises
- `README.md` - This documentation file

## 🚀 How to Use These Solutions

1. **Start with exercises**: Work through `exercises.py` in the tutorials directory
2. **Implement your solutions**: Fill in the TODO sections in each class
3. **Test your code**: Use the provided test functions at the bottom of `exercises.py`
4. **Compare with solutions**: Check `solutions.py` for complete implementations
5. **Understand the patterns**: Study how different magic methods work together

## 🎯 Learning Objectives

- **Magic Method Patterns**: Understand when and how to implement specific magic methods
- **Object Behavior Control**: Learn how magic methods control Python's built-in behavior
- **Practical Applications**: See real-world use cases for magic methods
- **Best Practices**: Learn proper implementation patterns and conventions

## 💡 Key Concepts Demonstrated

- **Container Operations**: `__getitem__`, `__setitem__`, `__len__`, `__contains__`
- **String Representation**: `__str__` vs `__repr__` usage
- **Operator Overloading**: Arithmetic and comparison operators
- **Context Management**: Resource cleanup with `with` statements
- **Dynamic Attributes**: Dynamic attribute creation and access with `__getattr__`, `__setattr__`, `__delattr__`, `__getattribute__`
- **Callable Objects**: Making objects behave like functions

## 🔍 Testing Your Solutions

Each exercise includes test functions that demonstrate expected behavior:

```python
# Example test usage
test_custom_string()      # Tests string-like behavior
test_performance_monitor() # Tests context manager
test_smart_dict()         # Tests dictionary-like behavior
test_fraction()           # Tests mathematical operations
test_dynamic_object()      # Tests dynamic attribute creation and access
test_config()             # Tests callable configuration
```

## 💡 Additional Practice Ideas

- Create custom data structures with intuitive syntax
- Build domain-specific languages using magic methods
- Implement context managers for your own resources
- Design classes that behave like built-in types
- Combine multiple magic methods for complex behaviors

## 🎯 Common Patterns to Master

- **Immutable Objects**: Using `__setitem__` to raise errors
- **Type Checking**: Proper `isinstance()` usage in magic methods
- **Return NotImplemented**: For unsupported operations
- **Exception Handling**: Graceful error handling in context managers
- **Attribute Delegation**: Using `__getattr__` for fallback behavior
- **Dynamic Attribute Creation**: Using `__setattr__` for dynamic attribute assignment
- **Attribute Access Control**: Using `__getattribute__` for complete attribute control
- **Infinite Recursion Prevention**: Careful handling of private attributes in magic methods
