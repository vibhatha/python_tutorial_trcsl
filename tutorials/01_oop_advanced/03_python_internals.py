#!/usr/bin/env python3
"""
Python Internals Tutorial - Understanding Python's Object Model

This tutorial covers:
1. How Python objects work under the hood
2. The __slots__ mechanism
3. Object lifecycle and garbage collection
4. Performance implications
5. Memory management
"""

# =============================================================================
# 1. PYTHON OBJECTS UNDER THE HOOD
# =============================================================================

# Every Python object has a type and a value
x = 42

# Objects are stored in memory with a header containing:
# - Reference count
# - Type pointer
# - Value data

# Let's look at object attributes
class SimpleObject:
    def __init__(self, value):
        self.value = value
    
    def method(self):
        return self.value

obj = SimpleObject(100)

# =============================================================================
# 2. THE __SLOTS__ MECHANISM
# =============================================================================

import sys

class RegularClass:
    def __init__(self, x, y):
        self.x = x
        self.y = y

# =============================================================================
# __SLOTS__ EXPLANATION
# =============================================================================
#
# __slots__ is a special class attribute that tells Python to use a more
# memory-efficient storage mechanism for instance attributes.
#
# How it works:
# 1. **Normal Classes**: Use a dictionary (__dict__) to store instance attributes
#    - Flexible but memory-intensive
#    - Can add new attributes dynamically
#    - Each instance has its own dictionary
#
# 2. **Slots Classes**: Use a fixed-size array-like structure
#    - Memory-efficient (no dictionary overhead)
#    - Faster attribute access
#    - Cannot add new attributes dynamically
#    - All instances share the same attribute layout
#
# Benefits:
# - **Memory Savings**: Can reduce memory usage by 40-50%
# - **Faster Access**: Direct array indexing vs dictionary lookup
# - **Prevents Typos**: Cannot accidentally create new attributes
#
# Limitations:
# - **No Dynamic Attributes**: Cannot add new attributes after creation
# - **Inheritance Issues**: Can cause problems with multiple inheritance
# - **Less Flexible**: Fixed attribute set
#
# When to use:
# - Classes with many instances (memory optimization)
# - Classes with fixed attribute set
# - Performance-critical code
# - When you want to prevent attribute creation errors
#
# When NOT to use:
# - Classes that need dynamic attributes
# - Classes with complex inheritance hierarchies
# - When flexibility is more important than performance

class RegularClass:
    def __init__(self, x, y):
        self.x = x
        self.y = y

class SlotsClass:
    __slots__ = ['x', 'y']
    
    def __init__(self, x, y):
        self.x = x
        self.y = y

# =============================================================================
# PRACTICAL DEMONSTRATION OF __SLOTS__
# =============================================================================

import sys
import time

def demonstrate_slots():
    print("=== __slots__ vs Regular Classes Demonstration ===")
    
    # Create instances
    regular = RegularClass(10, 20)
    slots = SlotsClass(10, 20)
    
    print(f"\n1. Memory Usage Comparison:")
    print(f"RegularClass instance: {sys.getsizeof(regular)} bytes")
    print(f"SlotsClass instance: {sys.getsizeof(slots)} bytes")
    print(f"Memory savings: {sys.getsizeof(regular) - sys.getsizeof(slots)} bytes per instance")
    
    # Create many instances to see the difference
    print(f"\n2. Memory Usage with 1000 instances:")
    regular_objects = [RegularClass(i, i+1) for i in range(1000)]
    slots_objects = [SlotsClass(i, i+1) for i in range(1000)]
    
    regular_memory = sum(sys.getsizeof(obj) for obj in regular_objects)
    slots_memory = sum(sys.getsizeof(obj) for obj in slots_objects)
    
    print(f"1000 RegularClass instances: {regular_memory:,} bytes")
    print(f"1000 SlotsClass instances: {slots_memory:,} bytes")
    print(f"Total memory savings: {regular_memory - slots_memory:,} bytes")
    print(f"Percentage savings: {((regular_memory - slots_memory) / regular_memory * 100):.1f}%")
    
    # Performance comparison
    print(f"\n3. Attribute Access Performance:")
    
    # Test attribute access speed
    iterations = 1000000
    
    start_time = time.time()
    for _ in range(iterations):
        _ = regular.x + regular.y
    regular_time = time.time() - start_time
    
    start_time = time.time()
    for _ in range(iterations):
        _ = slots.x + slots.y
    slots_time = time.time() - start_time
    
    print(f"RegularClass access: {regular_time:.4f} seconds")
    print(f"SlotsClass access: {slots_time:.4f} seconds")
    print(f"Speedup: {regular_time / slots_time:.2f}x faster")
    
    # Demonstrate dynamic attribute limitation
    print(f"\n4. Dynamic Attribute Behavior:")
    
    # Regular class can add new attributes
    regular.new_attr = "This works!"
    print(f"RegularClass can add attributes: {regular.new_attr}")
    
    # Slots class cannot add new attributes
    try:
        slots.new_attr = "This will fail!"
    except AttributeError as e:
        print(f"SlotsClass cannot add attributes: {e}")
    
    # Show what attributes each class has
    print(f"\n5. Available Attributes:")
    print(f"RegularClass attributes: {list(regular.__dict__.keys())}")
    print(f"SlotsClass attributes: {slots.__slots__}")
    
    # Show that slots class has no __dict__
    print(f"RegularClass has __dict__: {hasattr(regular, '__dict__')}")
    print(f"SlotsClass has __dict__: {hasattr(slots, '__dict__')}")

# Run the demonstration
demonstrate_slots()

# Create instances
regular = RegularClass(1, 2)
slots = SlotsClass(1, 2)

# Try to add new attributes
regular.z = 3  # This works

try:
    slots.z = 3  # This will fail
except AttributeError as e:
    pass

# =============================================================================
# 3. OBJECT LIFECYCLE
# =============================================================================

class LifecycleDemo:
    def __new__(cls, *args, **kwargs):
        # __new__ is called first to create the object
        return super().__new__(cls)
    
    def __init__(self, name):
        # __init__ is called to initialize the object
        self.name = name
    
    def __del__(self):
        # __del__ is called when the object is about to be destroyed
        pass

# =============================================================================
# 4. REFERENCE COUNTING AND GARBAGE COLLECTION
# =============================================================================

import gc

class ReferenceDemo:
    def __init__(self, name):
        self.name = name
    
    def __del__(self):
        pass

# Reference counting
obj1 = ReferenceDemo("obj1")
obj2 = obj1  # obj1 reference count increases
del obj2     # obj1 reference count decreases
del obj1     # obj1 reference count becomes 0, object is destroyed

# Circular references
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None
    
    def __del__(self):
        pass

# Create circular reference
node1 = Node(1)
node2 = Node(2)
node1.next = node2
node2.next = node1

# These objects won't be destroyed by reference counting alone
# The garbage collector will handle them
del node1
del node2

# Force garbage collection
gc.collect()

# =============================================================================
# 5. DESCRIPTORS AND PROPERTIES
# =============================================================================

class DescriptorDemo:
    """A simple descriptor that logs attribute access"""
    
    def __init__(self, name):
        self.name = name
    
    def __get__(self, instance, owner):
        if instance is None:
            return self
        return instance.__dict__.get(self.name)
    
    def __set__(self, instance, value):
        instance.__dict__[self.name] = value
    
    def __delete__(self, instance):
        del instance.__dict__[self.name]

class PropertyDemo:
    def __init__(self, value):
        self._value = value
    
    @property
    def value(self):
        """Getter for value"""
        return self._value
    
    @value.setter
    def value(self, new_value):
        """Setter for value with validation"""
        if new_value < 0:
            raise ValueError("Value must be non-negative")
        self._value = new_value
    
    @value.deleter
    def value(self):
        """Deleter for value"""
        del self._value

# =============================================================================
# 6. PERFORMANCE CONSIDERATIONS
# =============================================================================

import time

# Compare regular classes vs slots classes
class RegularBenchmark:
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z

class SlotsBenchmark:
    __slots__ = ['x', 'y', 'z']
    
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z

# Memory usage comparison
regular_objects = [RegularBenchmark(i, i+1, i+2) for i in range(1000)]
slots_objects = [SlotsBenchmark(i, i+1, i+2) for i in range(1000)]

# =============================================================================
# 7. WEAK REFERENCES
# =============================================================================

import weakref

class WeakRefDemo:
    def __init__(self, name):
        self.name = name
    
    def __del__(self):
        pass

# Create object and weak reference
obj = WeakRefDemo("test")
weak_ref = weakref.ref(obj)

# Access object through weak reference
if weak_ref() is not None:
    pass

# Delete the object
del obj

# Weak reference now returns None
if weak_ref() is None:
    pass

# =============================================================================
# 8. BEST PRACTICES
# =============================================================================

# ✓ Use __slots__ for classes with many instances and few attributes
# ✓ Be careful with __del__ - it's not guaranteed to be called
# ✓ Use weak references to avoid circular references
# ✓ Profile your code before optimizing
# ✓ Understand that Python objects have overhead
# ✓ Use properties for controlled attribute access
# ✓ Consider memory usage for large datasets

# =============================================================================
# 9. EXERCISES
# =============================================================================

# Exercise 1: Create a class that tracks all its instances
#             using weak references to avoid memory leaks.
#
# Exercise 2: Implement a descriptor that validates
#             attribute types and values.
#
# Exercise 3: Build a performance benchmark comparing
#             regular classes, slots classes, and dataclasses.
#
# Check the exercises.py file for detailed problem statements and
# solutions.py for complete implementations.

# =============================================================================
# 10. SUMMARY
# =============================================================================

# ✓ Python objects have type, value, and reference count
# ✓ __slots__ can reduce memory usage but limit flexibility
# ✓ Objects go through __new__, __init__, and __del__ lifecycle
# ✓ Reference counting handles most memory management
# ✓ Garbage collection handles circular references
# ✓ Descriptors and properties provide controlled attribute access
# ✓ Weak references help avoid memory leaks
