#!/usr/bin/env python3
"""
Comprehensive Solutions for Magic Methods Tutorial Exercises

This file contains complete solutions to all exercises in the Magic Methods module.
Remember to attempt the exercises yourself before checking these solutions!
"""

print("=" * 60)
print("MAGIC METHODS EXERCISES - COMPLETE SOLUTIONS")
print("=" * 60)

# =============================================================================
# EXERCISE 1: CUSTOM STRING REPRESENTATION
# =============================================================================

print("\n1. CUSTOM STRING REPRESENTATION")
print("-" * 40)

class Person:
    def __init__(self, name, age, city):
        self.name = name
        self.age = age
        self.city = city
    
    def __str__(self):
        """User-friendly string representation."""
        return f"Person: {self.name}, {self.age} years old, from {self.city}"
    
    def __repr__(self):
        """Developer-friendly string representation."""
        return f"Person(name='{self.name}', age={self.age}, city='{self.city}')"
    
    def __format__(self, format_spec):
        """Custom formatting support."""
        if format_spec == 'short':
            return f"{self.name} ({self.age})"
        elif format_spec == 'long':
            return f"{self.name} is {self.age} years old and lives in {self.city}"
        else:
            return str(self)

# Test the custom string representations
person = Person("Alice Johnson", 28, "New York")
print(f"str(person): {person}")
print(f"repr(person): {person}")
print(f"format(person, 'short'): {person:short}")
print(f"format(person, 'long'): {person:long}")

# =============================================================================
# EXERCISE 2: COMPARISON OPERATORS
# =============================================================================

print("\n2. COMPARISON OPERATORS")
print("-" * 40)

class Student:
    def __init__(self, name, grade, age):
        self.name = name
        self.grade = grade
        self.age = age
    
    def __eq__(self, other):
        """Equality comparison."""
        if not isinstance(other, Student):
            return False
        return self.grade == other.grade and self.age == other.age
    
    def __ne__(self, other):
        """Inequality comparison."""
        return not self == other
    
    def __lt__(self, other):
        """Less than comparison (by grade, then by age)."""
        if not isinstance(other, Student):
            return NotImplemented
        if self.grade != other.grade:
            return self.grade < other.grade
        return self.age < other.age
    
    def __le__(self, other):
        """Less than or equal comparison."""
        return self < other or self == other
    
    def __gt__(self, other):
        """Greater than comparison."""
        return not self <= other
    
    def __ge__(self, other):
        """Greater than or equal comparison."""
        return not self < other
    
    def __hash__(self):
        """Hash based on immutable attributes."""
        return hash((self.grade, self.age))
    
    def __str__(self):
        return f"Student({self.name}, grade={self.grade}, age={self.age})"

# Test comparison operators
student1 = Student("Alice", 85, 20)
student2 = Student("Bob", 85, 19)
student3 = Student("Charlie", 90, 21)

print(f"student1: {student1}")
print(f"student2: {student2}")
print(f"student3: {student3}")

print(f"\nComparisons:")
print(f"student1 == student2: {student1 == student2}")
print(f"student1 < student2: {student1 < student2}")
print(f"student1 < student3: {student1 < student3}")
print(f"student3 > student1: {student3 > student1}")

# Test hash functionality
students_set = {student1, student2, student3}
print(f"\nStudents in set: {len(students_set)}")

# =============================================================================
# EXERCISE 3: ARITHMETIC OPERATORS
# =============================================================================

print("\n3. ARITHMETIC OPERATORS")
print("-" * 40)

class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def __add__(self, other):
        """Vector addition."""
        if isinstance(other, Vector):
            return Vector(self.x + other.x, self.y + other.y)
        elif isinstance(other, (int, float)):
            return Vector(self.x + other, self.y + other)
        return NotImplemented
    
    def __sub__(self, other):
        """Vector subtraction."""
        if isinstance(other, Vector):
            return Vector(self.x - other.x, self.y - other.y)
        elif isinstance(other, (int, float)):
            return Vector(self.x - other, self.y - other)
        return NotImplemented
    
    def __mul__(self, other):
        """Vector multiplication (scalar or dot product)."""
        if isinstance(other, (int, float)):
            return Vector(self.x * other, self.y * other)
        elif isinstance(other, Vector):
            # Dot product
            return self.x * other.x + self.y * other.y
        return NotImplemented
    
    def __rmul__(self, other):
        """Right multiplication (scalar)."""
        return self * other
    
    def __truediv__(self, other):
        """Vector division by scalar."""
        if isinstance(other, (int, float)):
            if other == 0:
                raise ValueError("Cannot divide by zero")
            return Vector(self.x / other, self.y / other)
        return NotImplemented
    
    def __abs__(self):
        """Vector magnitude."""
        return (self.x ** 2 + self.y ** 2) ** 0.5
    
    def __str__(self):
        return f"Vector({self.x}, {self.y})"
    
    def __repr__(self):
        return f"Vector({self.x}, {self.y})"

# Test arithmetic operators
v1 = Vector(3, 4)
v2 = Vector(1, 2)

print(f"v1: {v1}")
print(f"v2: {v2}")
print(f"v1 + v2: {v1 + v2}")
print(f"v1 - v2: {v1 - v2}")
print(f"v1 * 2: {v1 * 2}")
print(f"2 * v1: {2 * v1}")
print(f"v1 * v2 (dot product): {v1 * v2}")
print(f"v1 / 2: {v1 / 2}")
print(f"|v1| (magnitude): {abs(v1)}")

# =============================================================================
# EXERCISE 4: CONTEXT MANAGER FOR FILE OPERATIONS
# =============================================================================

print("\n4. CONTEXT MANAGER FOR FILE OPERATIONS")
print("-" * 40)

import os
import tempfile

class FileManager:
    """Context manager for file operations with automatic cleanup."""
    
    def __init__(self, filename, mode='r', encoding='utf-8'):
        self.filename = filename
        self.mode = mode
        self.encoding = encoding
        self.file = None
        self.backup_created = False
        self.backup_filename = None
    
    def __enter__(self):
        """Enter the context and open the file."""
        # Create backup if writing
        if 'w' in self.mode or 'a' in self.mode:
            if os.path.exists(self.filename):
                self.backup_filename = f"{self.filename}.backup"
                os.rename(self.filename, self.backup_filename)
                self.backup_created = True
        
        # Open the file
        self.file = open(self.filename, self.mode, encoding=self.encoding)
        print(f"Opened file: {self.filename} in mode '{self.mode}'")
        return self.file
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Exit the context and handle cleanup."""
        if self.file:
            self.file.close()
            print(f"Closed file: {self.filename}")
        
        # Handle exceptions
        if exc_type is not None:
            print(f"Error occurred: {exc_val}")
            # Restore backup if there was an error
            if self.backup_created:
                if os.path.exists(self.filename):
                    os.remove(self.filename)
                os.rename(self.backup_filename, self.filename)
                print(f"Restored backup: {self.filename}")
                self.backup_created = False
            return False  # Don't suppress the exception
        
        # Remove backup if everything went well
        if self.backup_created and self.backup_filename:
            if os.path.exists(self.backup_filename):
                os.remove(self.backup_filename)
                print(f"Removed backup: {self.backup_filename}")
        
        return True

# Test the file manager
print("Testing FileManager with successful operation:")
with FileManager("test_file.txt", "w") as f:
    f.write("Hello, World!\n")
    f.write("This is a test file.\n")

print("\nTesting FileManager with error handling:")
try:
    with FileManager("test_file.txt", "w") as f:
        f.write("New content\n")
        raise ValueError("Simulated error")
except ValueError as e:
    print(f"Caught error: {e}")

# Clean up
if os.path.exists("test_file.txt"):
    os.remove("test_file.txt")

# =============================================================================
# EXERCISE 5: CUSTOM CONTAINER CLASS
# =============================================================================

print("\n5. CUSTOM CONTAINER CLASS")
print("-" * 40)

class SmartList:
    """A smart list with additional functionality."""
    
    def __init__(self, *items):
        self._data = list(items)
    
    def __len__(self):
        """Return the length of the list."""
        return len(self._data)
    
    def __getitem__(self, index):
        """Get item by index or slice."""
        return self._data[index]
    
    def __setitem__(self, index, value):
        """Set item by index or slice."""
        self._data[index] = value
    
    def __delitem__(self, index):
        """Delete item by index or slice."""
        del self._data[index]
    
    def __contains__(self, item):
        """Check if item is in the list."""
        return item in self._data
    
    def __iter__(self):
        """Iterate over the list."""
        return iter(self._data)
    
    def __reversed__(self):
        """Return reversed iterator."""
        return reversed(self._data)
    
    def append(self, item):
        """Add item to the end."""
        self._data.append(item)
    
    def extend(self, items):
        """Extend with items from iterable."""
        self._data.extend(items)
    
    def insert(self, index, item):
        """Insert item at index."""
        self._data.insert(index, item)
    
    def remove(self, item):
        """Remove first occurrence of item."""
        self._data.remove(item)
    
    def pop(self, index=-1):
        """Remove and return item at index."""
        return self._data.pop(index)
    
    def clear(self):
        """Remove all items."""
        self._data.clear()
    
    def count(self, item):
        """Count occurrences of item."""
        return self._data.count(item)
    
    def index(self, item):
        """Return index of first occurrence of item."""
        return self._data.index(item)
    
    def sort(self, key=None, reverse=False):
        """Sort the list."""
        self._data.sort(key=key, reverse=reverse)
    
    def reverse(self):
        """Reverse the list in place."""
        self._data.reverse()
    
    def __str__(self):
        return f"SmartList{self._data}"
    
    def __repr__(self):
        return f"SmartList{self._data}"

# Test the SmartList
smart_list = SmartList(1, 2, 3, 4, 5)
print(f"Original list: {smart_list}")
print(f"Length: {len(smart_list)}")
print(f"First item: {smart_list[0]}")
print(f"Last item: {smart_list[-1]}")
print(f"Contains 3: {3 in smart_list}")
print(f"Contains 10: {10 in smart_list}")

print("\nModifying the list:")
smart_list[0] = 10
print(f"After setting [0] = 10: {smart_list}")

smart_list.append(6)
print(f"After appending 6: {smart_list}")

smart_list.extend([7, 8, 9])
print(f"After extending with [7, 8, 9]: {smart_list}")

print(f"\nIterating:")
for item in smart_list:
    print(f"  {item}")

print(f"\nReversed:")
for item in reversed(smart_list):
    print(f"  {item}")

# =============================================================================
# EXERCISE 6: CALLABLE OBJECTS
# =============================================================================

print("\n6. CALLABLE OBJECTS")
print("-" * 40)

class FunctionCache:
    """A callable object that caches function results."""
    
    def __init__(self, func):
        self.func = func
        self.cache = {}
    
    def __call__(self, *args, **kwargs):
        """Make the object callable and implement caching."""
        # Create a key for the cache
        key = (args, tuple(sorted(kwargs.items())))
        
        if key in self.cache:
            print(f"Cache hit for {self.func.__name__}{args}")
            return self.cache[key]
        
        print(f"Cache miss for {self.func.__name__}{args}")
        result = self.func(*args, **kwargs)
        self.cache[key] = result
        return result
    
    def clear_cache(self):
        """Clear the cache."""
        self.cache.clear()
        print("Cache cleared")
    
    def get_cache_info(self):
        """Get information about the cache."""
        return {
            'size': len(self.cache),
            'keys': list(self.cache.keys()),
            'hits': len(self.cache)
        }

# Test the FunctionCache
def fibonacci(n):
    """Calculate the nth Fibonacci number."""
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

# Create a cached version
cached_fib = FunctionCache(fibonacci)

print("Testing cached Fibonacci:")
print(f"fib(5): {cached_fib(5)}")
print(f"fib(5): {cached_fib(5)}")  # Should use cache
print(f"fib(6): {cached_fib(6)}")
print(f"fib(6): {cached_fib(6)}")  # Should use cache

print(f"\nCache info: {cached_fib.get_cache_info()}")

# Test with different arguments
print(f"\nfib(3): {cached_fib(3)}")
print(f"fib(4): {cached_fib(4)}")

cached_fib.clear_cache()
print(f"After clearing cache: {cached_fib.get_cache_info()}")

# =============================================================================
# EXERCISE 7: ATTRIBUTE ACCESS CONTROL
# =============================================================================

print("\n7. ATTRIBUTE ACCESS CONTROL")
print("-" * 40)

class SecureObject:
    """An object with controlled attribute access."""
    
    def __init__(self, **kwargs):
        # Store attributes in private dict
        self._data = {}
        self._readonly = set()
        self._private = set()
        
        # Set initial attributes
        for key, value in kwargs.items():
            self._data[key] = value
    
    def __getattr__(self, name):
        """Handle attribute access."""
        if name in self._data:
            return self._data[name]
        raise AttributeError(f"'{self.__class__.__name__}' object has no attribute '{name}'")
    
    def __setattr__(self, name, value):
        """Handle attribute setting."""
        if name.startswith('_'):
            # Allow setting of private attributes
            super().__setattr__(name, value)
        elif name in self._readonly:
            raise AttributeError(f"Attribute '{name}' is read-only")
        elif name in self._private:
            raise AttributeError(f"Attribute '{name}' is private")
        else:
            self._data[name] = value
    
    def __delattr__(self, name):
        """Handle attribute deletion."""
        if name in self._readonly:
            raise AttributeError(f"Attribute '{name}' is read-only")
        elif name in self._private:
            raise AttributeError(f"Attribute '{name}' is private")
        elif name in self._data:
            del self._data[name]
        else:
            raise AttributeError(f"'{self.__class__.__name__}' object has no attribute '{name}'")
    
    def make_readonly(self, *names):
        """Make attributes read-only."""
        for name in names:
            if name in self._data:
                self._readonly.add(name)
    
    def make_private(self, *names):
        """Make attributes private (cannot be modified or deleted)."""
        for name in names:
            if name in self._data:
                self._private.add(name)
    
    def get_attributes(self):
        """Get all public attributes."""
        return {k: v for k, v in self._data.items() if k not in self._private}

# Test the SecureObject
secure_obj = SecureObject(name="Alice", age=25, city="New York")
print(f"Initial object: {secure_obj.get_attributes()}")

print("\nSetting attributes:")
secure_obj.name = "Alicia"
secure_obj.age = 26
print(f"After changes: {secure_obj.get_attributes()}")

print("\nMaking 'age' read-only:")
secure_obj.make_readonly('age')
try:
    secure_obj.age = 27
except AttributeError as e:
    print(f"Error: {e}")

print("\nMaking 'city' private:")
secure_obj.make_private('city')
try:
    secure_obj.city = "Los Angeles"
except AttributeError as e:
    print(f"Error: {e}")

try:
    del secure_obj.city
except AttributeError as e:
    print(f"Error deleting: {e}")

print(f"Final attributes: {secure_obj.get_attributes()}")

# =============================================================================
# EXERCISE 8: ITERATOR PROTOCOL
# =============================================================================

print("\n8. ITERATOR PROTOCOL")
print("-=" * 40)

class RangeIterator:
    """Custom iterator that mimics Python's range behavior."""
    
    def __init__(self, start, stop, step=1):
        self.start = start
        self.stop = stop
        self.step = step
        self.current = start
    
    def __iter__(self):
        """Return self as an iterator."""
        return self
    
    def __next__(self):
        """Get the next value in the sequence."""
        if (self.step > 0 and self.current >= self.stop) or \
           (self.step < 0 and self.current <= self.stop):
            raise StopIteration
        
        result = self.current
        self.current += self.step
        return result

class CustomRange:
    """Custom range class with iterator support."""
    
    def __init__(self, start, stop=None, step=1):
        if stop is None:
            self.start = 0
            self.stop = start
        else:
            self.start = start
            self.stop = stop
        self.step = step
    
    def __iter__(self):
        """Return an iterator for this range."""
        return RangeIterator(self.start, self.stop, self.step)
    
    def __len__(self):
        """Return the length of the range."""
        if self.step == 0:
            raise ValueError("Step cannot be zero")
        
        if self.step > 0:
            if self.start >= self.stop:
                return 0
            return (self.stop - self.start + self.step - 1) // self.step
        else:
            if self.start <= self.stop:
                return 0
            return (self.start - self.stop - self.step - 1) // (-self.step)
    
    def __contains__(self, item):
        """Check if item is in the range."""
        if self.step == 0:
            raise ValueError("Step cannot be zero")
        
        if self.step > 0:
            return self.start <= item < self.stop and (item - self.start) % self.step == 0
        else:
            return self.stop < item <= self.start and (item - self.start) % self.step == 0
    
    def __getitem__(self, index):
        """Get item by index."""
        if isinstance(index, slice):
            # Handle slicing
            start = index.start if index.start is not None else 0
            stop = index.stop if index.stop is not None else len(self)
            step = index.step if index.step is not None else 1
            
            new_start = self.start + start * self.step
            new_stop = self.start + stop * self.step
            new_step = self.step * step
            
            return CustomRange(new_start, new_stop, new_step)
        else:
            # Handle integer indexing
            if index < 0:
                index += len(self)
            if 0 <= index < len(self):
                return self.start + index * self.step
            raise IndexError("Range index out of range")
    
    def __str__(self):
        if self.step == 1:
            return f"CustomRange({self.start}, {self.stop})"
        else:
            return f"CustomRange({self.start}, {self.stop}, {self.step})"
    
    def __repr__(self):
        return self.__str__()

# Test the CustomRange
print("Testing CustomRange:")
custom_range = CustomRange(0, 10, 2)
print(f"Range: {custom_range}")
print(f"Length: {len(custom_range)}")

print("\nIterating:")
for item in custom_range:
    print(f"  {item}")

print(f"\nContains 4: {4 in custom_range}")
print(f"Contains 5: {5 in custom_range}")

print(f"\nIndexing:")
print(f"custom_range[0]: {custom_range[0]}")
print(f"custom_range[1]: {custom_range[1]}")
print(f"custom_range[-1]: {custom_range[-1]}")

print(f"\nSlicing:")
slice_result = custom_range[1:3]
print(f"custom_range[1:3]: {slice_result}")

# =============================================================================
# EXERCISE 9: CONTEXT MANAGER CHAINING
# =============================================================================

print("\n9. CONTEXT MANAGER CHAINING")
print("-" * 40)

import time
import threading

class Timer:
    """Context manager for timing operations."""
    
    def __init__(self, name="Operation"):
        self.name = name
        self.start_time = None
    
    def __enter__(self):
        self.start_time = time.time()
        print(f"Starting {self.name}...")
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        end_time = time.time()
        duration = end_time - self.start_time
        print(f"Finished {self.name} in {duration:.4f} seconds")
        return False

class LoggingContext:
    """Context manager for logging operations."""
    
    def __init__(self, operation_name):
        self.operation_name = operation_name
        self.thread_id = threading.get_ident()
    
    def __enter__(self):
        print(f"[Thread {self.thread_id}] Entering {self.operation_name}")
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is None:
            print(f"[Thread {self.thread_id}] Successfully completed {self.operation_name}")
        else:
            print(f"[Thread {self.thread_id}] Error in {self.operation_name}: {exc_val}")
        return False

class ResourceTracker:
    """Context manager for tracking resource usage."""
    
    def __init__(self, resource_name):
        self.resource_name = resource_name
        self.usage_count = 0
    
    def __enter__(self):
        print(f"Acquiring {self.resource_name}")
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        print(f"Releasing {self.resource_name} (used {self.usage_count} times)")
        return False
    
    def use(self):
        """Mark resource as used."""
        self.usage_count += 1
        print(f"Using {self.resource_name} (usage #{self.usage_count})")

# Test chaining context managers
print("Testing chained context managers:")

with Timer("Database Operation"), \
     LoggingContext("Database Query"), \
     ResourceTracker("Database Connection"):
    
    # Simulate some work
    time.sleep(0.1)
    print("  Executing database query...")
    time.sleep(0.1)

print("\nTesting with error handling:")
try:
    with Timer("Risky Operation"), \
         LoggingContext("Data Processing"), \
         ResourceTracker("Memory"):
        
        print("  Processing data...")
        raise ValueError("Simulated error")
except ValueError as e:
    print(f"  Caught error: {e}")

# =============================================================================
# EXERCISE 10: ADVANCED OPERATOR OVERLOADING
# =============================================================================

print("\n10. ADVANCED OPERATOR OVERLOADING")
print("-" * 40)

class Matrix:
    """A simple matrix class with operator overloading."""
    
    def __init__(self, data):
        """Initialize matrix with 2D data."""
        if not data or not isinstance(data[0], list):
            raise ValueError("Data must be a 2D list")
        
        # Ensure all rows have the same length
        row_length = len(data[0])
        for row in data:
            if len(row) != row_length:
                raise ValueError("All rows must have the same length")
        
        self.data = data
        self.rows = len(data)
        self.cols = row_length
    
    def __add__(self, other):
        """Matrix addition."""
        if not isinstance(other, Matrix):
            return NotImplemented
        
        if self.rows != other.rows or self.cols != other.cols:
            raise ValueError("Matrices must have the same dimensions")
        
        result = []
        for i in range(self.rows):
            row = []
            for j in range(self.cols):
                row.append(self.data[i][j] + other.data[i][j])
            result.append(row)
        
        return Matrix(result)
    
    def __sub__(self, other):
        """Matrix subtraction."""
        if not isinstance(other, Matrix):
            return NotImplemented
        
        if self.rows != other.rows or self.cols != other.cols:
            raise ValueError("Matrices must have the same dimensions")
        
        result = []
        for i in range(self.rows):
            row = []
            for j in range(self.cols):
                row.append(self.data[i][j] - other.data[i][j])
            result.append(row)
        
        return Matrix(result)
    
    def __mul__(self, other):
        """Matrix multiplication or scalar multiplication."""
        if isinstance(other, (int, float)):
            # Scalar multiplication
            result = []
            for i in range(self.rows):
                row = []
                for j in range(self.cols):
                    row.append(self.data[i][j] * other)
                result.append(row)
            return Matrix(result)
        
        elif isinstance(other, Matrix):
            # Matrix multiplication
            if self.cols != other.rows:
                raise ValueError("Matrix dimensions incompatible for multiplication")
            
            result = []
            for i in range(self.rows):
                row = []
                for j in range(other.cols):
                    element = 0
                    for k in range(self.cols):
                        element += self.data[i][k] * other.data[k][j]
                    row.append(element)
                result.append(row)
            
            return Matrix(result)
        
        return NotImplemented
    
    def __rmul__(self, other):
        """Right scalar multiplication."""
        return self * other
    
    def __eq__(self, other):
        """Matrix equality."""
        if not isinstance(other, Matrix):
            return False
        
        if self.rows != other.rows or self.cols != other.cols:
            return False
        
        for i in range(self.rows):
            for j in range(self.cols):
                if self.data[i][j] != other.data[i][j]:
                    return False
        
        return True
    
    def __getitem__(self, index):
        """Get element by row and column indices."""
        if isinstance(index, tuple) and len(index) == 2:
            row, col = index
            return self.data[row][col]
        raise IndexError("Matrix indexing requires (row, col) tuple")
    
    def __setitem__(self, index, value):
        """Set element by row and column indices."""
        if isinstance(index, tuple) and len(index) == 2:
            row, col = index
            self.data[row][col] = value
        else:
            raise IndexError("Matrix indexing requires (row, col) tuple")
    
    def transpose(self):
        """Return the transpose of the matrix."""
        result = []
        for j in range(self.cols):
            row = []
            for i in range(self.rows):
                row.append(self.data[i][j])
            result.append(row)
        return Matrix(result)
    
    def __str__(self):
        """String representation of the matrix."""
        return '\n'.join([' '.join(map(str, row)) for row in self.data])
    
    def __repr__(self):
        """Detailed representation of the matrix."""
        return f"Matrix({self.data})"

# Test the Matrix class
print("Testing Matrix class:")

# Create matrices
m1 = Matrix([[1, 2], [3, 4]])
m2 = Matrix([[5, 6], [7, 8]])

print(f"Matrix 1:\n{m1}")
print(f"\nMatrix 2:\n{m2}")

print(f"\nMatrix addition:")
result_add = m1 + m2
print(result_add)

print(f"\nMatrix subtraction:")
result_sub = m1 - m2
print(result_sub)

print(f"\nScalar multiplication (2 * m1):")
result_scalar = 2 * m1
print(result_scalar)

print(f"\nMatrix multiplication:")
result_mul = m1 * m2
print(result_mul)

print(f"\nMatrix equality:")
print(f"m1 == m1: {m1 == m1}")
print(f"m1 == m2: {m1 == m2}")

print(f"\nMatrix indexing:")
print(f"m1[0, 1]: {m1[0, 1]}")

print(f"\nMatrix transpose:")
print(m1.transpose())

print("\n" + "=" * 60)
print("ALL MAGIC METHODS SOLUTIONS COMPLETED!")
print("=" * 60)
print("Remember to:")
print("1. Understand how magic methods control Python's behavior")
print("2. Practice implementing these patterns in your own classes")
print("3. Think about user experience when designing interfaces")
print("4. Combine multiple magic methods for powerful functionality")
