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

1. **Study the examples**: Run the example code in each section
2. **Practice with exercises**: Work on the exercises in `exercises.py`
3. **Get hints if needed**: Run `python solutions.py hints` for guidance
4. **Check solutions**: Compare with complete solutions in `solutions.py`
5. **Review comprehensive solutions**: See `solutions/02_magic_methods/comprehensive_solutions.py`

## 📁 Files in This Module

### Example Files
- `01_core_magic_methods.py` - Basic magic methods and object lifecycle
- `02_context_managers.py` - Context managers and resource management
- `03_attribute_access.py` - Dynamic attribute handling
- `04_operator_overloading.py` - Custom operator behavior

### Exercise Files
- `exercises.py` - Practice problems (imports from solutions directory)
- `solutions.py` - Solutions reference (imports from solutions directory)

### Solutions Directory
Complete implementations and solutions are located in `solutions/02_magic_methods/`:
- `exercises.py` - Original exercise definitions
- `solutions.py` - Complete solutions to all exercises
- `comprehensive_solutions.py` - All solutions combined
- `README.md` - Solutions documentation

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
