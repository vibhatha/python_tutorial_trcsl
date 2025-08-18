"""
Magic Methods Exercises

Practice problems for implementing magic methods and understanding
Python's object behavior control mechanisms.
"""

from typing import Any, List, Union, Optional
import time


# Exercise 1: Custom String Class
class CustomString:
    """
    Implement a custom string class with the following magic methods:
    - __init__, __str__, __repr__
    - __len__, __getitem__, __setitem__
    - __add__, __mul__, __eq__, __lt__
    - __contains__
    
    The class should behave like a string but with some custom behavior.
    """
    
    def __init__(self, value: str = ""):
        """Initialize with a string value."""
        # TODO: Implement this method
        pass
    
    def __str__(self) -> str:
        """Return string representation."""
        # TODO: Implement this method
        pass
    
    def __repr__(self) -> str:
        """Return detailed string representation."""
        # TODO: Implement this method
        pass
    
    def __len__(self) -> int:
        """Return the length of the string."""
        # TODO: Implement this method
        pass
    
    def __getitem__(self, index: Union[int, slice]) -> 'CustomString':
        """Get character or slice at index."""
        # TODO: Implement this method
        pass
    
    def __setitem__(self, index: int, value: str) -> None:
        """Set character at index (should raise TypeError for strings are immutable)."""
        # TODO: Implement this method
        pass
    
    def __add__(self, other: Union[str, 'CustomString']) -> 'CustomString':
        """Concatenate with another string or CustomString."""
        # TODO: Implement this method
        pass
    
    def __mul__(self, n: int) -> 'CustomString':
        """Repeat the string n times."""
        # TODO: Implement this method
        pass
    
    def __eq__(self, other: Any) -> bool:
        """Check equality with another object."""
        # TODO: Implement this method
        pass
    
    def __lt__(self, other: Union[str, 'CustomString']) -> bool:
        """Compare lexicographically."""
        # TODO: Implement this method
        pass
    
    def __contains__(self, item: str) -> bool:
        """Check if substring is contained."""
        # TODO: Implement this method
        pass


# Exercise 2: Context Manager for Performance Monitoring
class PerformanceMonitor:
    """
    Implement a context manager that monitors the performance of code blocks.
    
    Requirements:
    - __enter__ should start timing and return self
    - __exit__ should stop timing and print performance statistics
    - Should track memory usage (simulated)
    - Should handle exceptions gracefully
    """
    
    def __init__(self, name: str = "Operation"):
        """Initialize with operation name."""
        # TODO: Implement this method
        pass
    
    def __enter__(self):
        """Start monitoring performance."""
        # TODO: Implement this method
        pass
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Stop monitoring and report results."""
        # TODO: Implement this method
        pass


# Exercise 3: Smart Dictionary with Default Values
class SmartDict:
    """
    Implement a dictionary-like object with smart default values.
    
    Requirements:
    - __getitem__, __setitem__, __delitem__
    - __getattr__, __setattr__, __delattr__
    - __len__, __contains__, __iter__
    - __eq__, __str__, __repr__
    - Should provide default values for missing keys
    - Should track access patterns
    """
    
    def __init__(self, default_factory=None, **kwargs):
        """Initialize with optional default factory and initial items."""
        # TODO: Implement this method
        pass
    
    def __getitem__(self, key: Any) -> Any:
        """Get item with default value if key doesn't exist."""
        # TODO: Implement this method
        pass
    
    def __setitem__(self, key: Any, value: Any) -> None:
        """Set item."""
        # TODO: Implement this method
        pass
    
    def __delitem__(self, key: Any) -> None:
        """Delete item."""
        # TODO: Implement this method
        pass
    
    def __getattr__(self, name: str) -> Any:
        """Get attribute (fallback to dictionary access)."""
        # TODO: Implement this method
        pass
    
    def __setattr__(self, name: str, value: Any) -> None:
        """Set attribute."""
        # TODO: Implement this method
        pass
    
    def __len__(self) -> int:
        """Return number of items."""
        # TODO: Implement this method
        pass
    
    def __contains__(self, key: Any) -> bool:
        """Check if key exists."""
        # TODO: Implement this method
        pass
    
    def __iter__(self):
        """Iterate over keys."""
        # TODO: Implement this method
        pass
    
    def __eq__(self, other: Any) -> bool:
        """Check equality."""
        # TODO: Implement this method
        pass
    
    def __str__(self) -> str:
        """String representation."""
        # TODO: Implement this method
        pass
    
    def __repr__(self) -> str:
        """Detailed representation."""
        # TODO: Implement this method
        pass


# Exercise 4: Mathematical Fraction Class
class Fraction:
    """
    Implement a fraction class with full mathematical operator support.
    
    Requirements:
    - __init__, __str__, __repr__
    - Arithmetic: __add__, __sub__, __mul__, __truediv__, __floordiv__
    - Comparison: __eq__, __lt__, __le__, __gt__, __ge__
    - Unary: __neg__, __pos__, __abs__
    - Should handle simplification automatically
    - Should handle invalid operations (division by zero, etc.)
    """
    
    def __init__(self, numerator: int, denominator: int = 1):
        """Initialize fraction with numerator and denominator."""
        # TODO: Implement this method
        pass
    
    def __str__(self) -> str:
        """Return string representation."""
        # TODO: Implement this method
        pass
    
    def __repr__(self) -> str:
        """Return detailed representation."""
        # TODO: Implement this method
        pass
    
    def __add__(self, other: Union[int, 'Fraction']) -> 'Fraction':
        """Add fractions or fraction and integer."""
        # TODO: Implement this method
        pass
    
    def __sub__(self, other: Union[int, 'Fraction']) -> 'Fraction':
        """Subtract fractions or fraction and integer."""
        # TODO: Implement this method
        pass
    
    def __mul__(self, other: Union[int, 'Fraction']) -> 'Fraction':
        """Multiply fractions or fraction and integer."""
        # TODO: Implement this method
        pass
    
    def __truediv__(self, other: Union[int, 'Fraction']) -> 'Fraction':
        """Divide fractions or fraction and integer."""
        # TODO: Implement this method
        pass
    
    def __floordiv__(self, other: Union[int, 'Fraction']) -> 'Fraction':
        """Integer division."""
        # TODO: Implement this method
        pass
    
    def __eq__(self, other: Any) -> bool:
        """Check equality."""
        # TODO: Implement this method
        pass
    
    def __lt__(self, other: Union[int, 'Fraction']) -> bool:
        """Less than comparison."""
        # TODO: Implement this method
        pass
    
    def __le__(self, other: Union[int, 'Fraction']) -> bool:
        """Less than or equal comparison."""
        # TODO: Implement this method
        pass
    
    def __gt__(self, other: Union[int, 'Fraction']) -> bool:
        """Greater than comparison."""
        # TODO: Implement this method
        pass
    
    def __ge__(self, other: Union[int, 'Fraction']) -> bool:
        """Greater than or equal comparison."""
        # TODO: Implement this method
        pass
    
    def __neg__(self) -> 'Fraction':
        """Negation."""
        # TODO: Implement this method
        pass
    
    def __pos__(self) -> 'Fraction':
        """Positive."""
        # TODO: Implement this method
        pass
    
    def __abs__(self) -> 'Fraction':
        """Absolute value."""
        # TODO: Implement this method
        pass


# Exercise 5: Dynamic Object with Attribute Control
class DynamicObject:
    """
    Implement an object that allows dynamic attribute creation and access.
    
    Requirements:
    - __getattr__ should handle missing attributes gracefully
    - __setattr__ should allow setting any attribute
    - __delattr__ should allow deleting any attribute
    - __getattribute__ should track all attribute access
    - Should provide default values for missing attributes
    - Should log all attribute operations
    """
    
    def __init__(self, **kwargs):
        """Initialize with optional initial attributes."""
        # TODO: Implement this method
        pass
    
    def __getattr__(self, name: str) -> Any:
        """Handle missing attributes."""
        # TODO: Implement this method
        pass
    
    def __setattr__(self, name: str, value: Any) -> None:
        """Set any attribute."""
        # TODO: Implement this method
        pass
    
    def __delattr__(self, name: str) -> None:
        """Delete any attribute."""
        # TODO: Implement this method
        pass
    
    def __getattribute__(self, name: str) -> Any:
        """Track all attribute access."""
        # TODO: Implement this method
        pass


# Exercise 6: Callable Configuration Object
class Config:
    """
    Implement a configuration object that can be called like a function.
    
    Requirements:
    - __call__ should return configuration values
    - __getitem__, __setitem__ for dictionary-like access
    - __getattr__, __setattr__ for attribute-like access
    - __contains__, __len__, __iter__
    - Should support nested configurations
    - Should validate configuration values
    """
    
    def __init__(self, **kwargs):
        """Initialize with configuration values."""
        # TODO: Implement this method
        pass
    
    def __call__(self, key: str, default: Any = None) -> Any:
        """Get configuration value with optional default."""
        # TODO: Implement this method
        pass
    
    def __getitem__(self, key: str) -> Any:
        """Get configuration value."""
        # TODO: Implement this method
        pass
    
    def __setitem__(self, key: str, value: Any) -> None:
        """Set configuration value."""
        # TODO: Implement this method
        pass
    
    def __getattr__(self, name: str) -> Any:
        """Get configuration value as attribute."""
        # TODO: Implement this method
        pass
    
    def __setattr__(self, name: str, value: Any) -> None:
        """Set configuration value as attribute."""
        # TODO: Implement this method
        pass
    
    def __contains__(self, key: str) -> bool:
        """Check if key exists."""
        # TODO: Implement this method
        pass
    
    def __len__(self) -> int:
        """Return number of configuration items."""
        # TODO: Implement this method
        pass
    
    def __iter__(self):
        """Iterate over configuration keys."""
        # TODO: Implement this method
        pass


# Test functions for exercises
def test_custom_string():
    """Test the CustomString implementation."""
    print("Testing CustomString...")
    
    # Create instances
    s1 = CustomString("Hello")
    s2 = CustomString("World")
    
    # Test basic operations
    print(f"s1 = {s1}")
    print(f"len(s1) = {len(s1)}")
    print(f"s1[0] = {s1[0]}")
    print(f"s1 + s2 = {s1 + s2}")
    print(f"s1 * 3 = {s1 * 3}")
    print(f"s1 == 'Hello' = {s1 == 'Hello'}")
    print(f"'ll' in s1 = {'ll' in s1}")


def test_performance_monitor():
    """Test the PerformanceMonitor implementation."""
    print("\nTesting PerformanceMonitor...")
    
    with PerformanceMonitor("Test Operation"):
        # Simulate some work
        time.sleep(0.1)
        print("Performing test operation...")
        time.sleep(0.05)


def test_smart_dict():
    """Test the SmartDict implementation."""
    print("\nTesting SmartDict...")
    
    # Test with default factory
    d = SmartDict(default_factory=lambda: "default")
    d["key1"] = "value1"
    
    print(f"d['key1'] = {d['key1']}")
    print(f"d['missing'] = {d['missing']}")
    print(f"len(d) = {len(d)}")
    print(f"'key1' in d = {'key1' in d}")


def test_fraction():
    """Test the Fraction implementation."""
    print("\nTesting Fraction...")
    
    f1 = Fraction(1, 2)
    f2 = Fraction(1, 3)
    
    print(f"f1 = {f1}")
    print(f"f2 = {f2}")
    print(f"f1 + f2 = {f1 + f2}")
    print(f"f1 * f2 = {f1 * f2}")
    print(f"f1 < f2 = {f1 < f2}")
    print(f"-f1 = {-f1}")


def test_dynamic_object():
    """Test the DynamicObject implementation."""
    print("\nTesting DynamicObject...")
    
    # Create object with initial attributes
    obj = DynamicObject(x=10, y=20)
    
    # Access existing attributes
    print(f"obj.x = {obj.x}")
    print(f"obj.y = {obj.y}")
    
    # Access non-existent attributes (should use __getattr__)
    print(f"obj.unknown = {obj.unknown}")
    print(f"obj.dynamic_attr = {obj.dynamic_attr}")
    
    # Set new attributes
    obj.new_attr = "Hello"
    obj.z = 30
    
    # Delete attributes
    del obj.x
    print(f"After deletion, obj.x = {obj.x}")


def test_config():
    """Test the Config implementation."""
    print("\nTesting Config...")
    
    config = Config(database="localhost", port=5432)
    
    print(f"config('database') = {config('database')}")
    print(f"config['port'] = {config['port']}")
    print(f"config.database = {config.database}")
    print(f"len(config) = {len(config)}")


if __name__ == "__main__":
    print("Magic Methods Exercises")
    print("=" * 50)
    
    # Uncomment the tests you want to run after implementing the classes
    # test_custom_string()
    # test_performance_monitor()
    # test_smart_dict()
    # test_fraction()
    # test_dynamic_object()
    # test_config()
    
    print("\nImplement the TODO sections in each class to complete the exercises!")
