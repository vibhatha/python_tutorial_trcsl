# Module 2: Magic Methods and Python Internals

## 🎯 Learning Objectives

By the end of this module, you will understand:
- How Python's magic methods control object behavior
- When and how to implement custom magic methods
- Context managers and their implementation
- Advanced attribute access patterns
- Operator overloading and custom behavior

## 📚 Topics Covered

### 1. Core Magic Methods
- `__init__`, `__new__`, `__del__` - Object lifecycle
- `__str__`, `__repr__` - String representation
- `__eq__`, `__lt__`, `__hash__` - Comparison and hashing
- `__call__` - Making objects callable

### 2. Context Managers
- `__enter__`, `__exit__` - Resource management
- The `with` statement and its magic
- Practical examples: file handling, database connections

### 3. Attribute Access
- `__getattr__`, `__setattr__`, `__delattr__` - Dynamic attributes
- `__getattribute__` - Complete attribute control
- Descriptors and properties

### 4. Operator Overloading
- Arithmetic operators: `__add__`, `__sub__`, `__mul__`, etc.
- Comparison operators: `__eq__`, `__ne__`, `__lt__`, etc.
- Container operations: `__getitem__`, `__setitem__`, `__len__`

## 🚀 Getting Started

1. Read through the theory sections
2. Run the example code in each section
3. Complete the exercises
4. Check your solutions against the provided answers

## 📁 Files in This Module

- `01_core_magic_methods.py` - Basic magic methods and object lifecycle
- `02_context_managers.py` - Context managers and resource management
- `03_attribute_access.py` - Dynamic attribute handling
- `04_operator_overloading.py` - Custom operator behavior
- `exercises.py` - Practice problems
- `solutions.py` - Complete solutions to exercises

## ⚠️ Prerequisites

- Understanding of Python classes and objects
- Basic knowledge of inheritance
- Familiarity with Python's built-in types

## 🔍 Key Concepts to Master

- **Magic Methods**: Special methods that Python calls automatically
- **Context Managers**: Clean resource management with `with` statements
- **Descriptors**: Objects that control attribute access
- **Operator Overloading**: Custom behavior for built-in operators

## 💡 Pro Tips

- Magic methods are called automatically by Python - you don't call them directly
- Use `__repr__` for debugging and `__str__` for user-friendly output
- Context managers ensure resources are properly cleaned up
- Operator overloading should make your objects behave intuitively
- Always implement `__eq__` and `__hash__` together for hashable objects

## 🎯 Common Use Cases

- Custom data structures with intuitive syntax
- Resource management (files, databases, network connections)
- Mathematical objects (vectors, matrices, complex numbers)
- Domain-specific languages and APIs
- Testing and mocking frameworks
