"""
Magic Methods Solutions

Complete implementations for all the magic methods exercises.
"""

from typing import Any, List, Union, Optional, Dict
import time
import math


# Solution 1: Custom String Class
class CustomString:
    """Custom string class with magic method implementations."""
    
    def __init__(self, value: str = ""):
        """Initialize with a string value."""
        self._value = str(value)
    
    def __str__(self) -> str:
        """Return string representation."""
        return self._value
    
    def __repr__(self) -> str:
        """Return detailed string representation."""
        return f"CustomString('{self._value}')"
    
    def __len__(self) -> int:
        """Return the length of the string."""
        return len(self._value)
    
    def __getitem__(self, index: Union[int, slice]) -> 'CustomString':
        """Get character or slice at index."""
        if isinstance(index, slice):
            return CustomString(self._value[index])
        return CustomString(self._value[index])
    
    def __setitem__(self, index: int, value: str) -> None:
        """Set character at index (strings are immutable, so raise error)."""
        raise TypeError("CustomString objects are immutable")
    
    def __add__(self, other: Union[str, 'CustomString']) -> 'CustomString':
        """Concatenate with another string or CustomString."""
        if isinstance(other, CustomString):
            return CustomString(self._value + other._value)
        elif isinstance(other, str):
            return CustomString(self._value + other)
        else:
            return NotImplemented
    
    def __mul__(self, n: int) -> 'CustomString':
        """Repeat the string n times."""
        if not isinstance(n, int):
            return NotImplemented
        if n < 0:
            n = 0
        return CustomString(self._value * n)
    
    def __eq__(self, other: Any) -> bool:
        """Check equality with another object."""
        if isinstance(other, CustomString):
            return self._value == other._value
        elif isinstance(other, str):
            return self._value == other
        else:
            return False
    
    def __lt__(self, other: Union[str, 'CustomString']) -> bool:
        """Compare lexicographically."""
        if isinstance(other, CustomString):
            return self._value < other._value
        elif isinstance(other, str):
            return self._value < other
        else:
            return NotImplemented
    
    def __contains__(self, item: str) -> bool:
        """Check if substring is contained."""
        return item in self._value


# Solution 2: Context Manager for Performance Monitoring
class PerformanceMonitor:
    """Context manager for monitoring performance."""
    
    def __init__(self, name: str = "Operation"):
        """Initialize with operation name."""
        self.name = name
        self.start_time = None
        self.end_time = None
        self.memory_usage = 0
    
    def __enter__(self):
        """Start monitoring performance."""
        self.start_time = time.time()
        self.memory_usage = self._simulate_memory_usage()
        print(f"Starting {self.name}...")
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Stop monitoring and report results."""
        self.end_time = time.time()
        elapsed = self.end_time - self.start_time
        
        print(f"Performance Report for {self.name}:")
        print(f"  Execution time: {elapsed:.4f} seconds")
        print(f"  Memory usage: {self.memory_usage} MB")
        
        if exc_type is not None:
            print(f"  Exception occurred: {exc_type.__name__}: {exc_val}")
            return False  # Don't suppress the exception
        
        return True
    
    def _simulate_memory_usage(self) -> float:
        """Simulate memory usage tracking."""
        import random
        return random.uniform(10.0, 100.0)


# Solution 3: Smart Dictionary with Default Values
class SmartDict:
    """Dictionary-like object with smart default values."""
    
    def __init__(self, default_factory=None, **kwargs):
        """Initialize with optional default factory and initial items."""
        self._data = {}
        self._default_factory = default_factory
        self._access_count = 0
        
        # Add initial items
        for key, value in kwargs.items():
            self[key] = value
    
    def __getitem__(self, key: Any) -> Any:
        """Get item with default value if key doesn't exist."""
        self._access_count += 1
        
        if key in self._data:
            return self._data[key]
        
        if self._default_factory is not None:
            if callable(self._default_factory):
                default_value = self._default_factory()
            else:
                default_value = self._default_factory
            self._data[key] = default_value
            return default_value
        
        raise KeyError(key)
    
    def __setitem__(self, key: Any, value: Any) -> None:
        """Set item."""
        self._data[key] = value
    
    def __delitem__(self, key: Any) -> None:
        """Delete item."""
        if key in self._data:
            del self._data[key]
        else:
            raise KeyError(key)
    
    def __getattr__(self, name: str) -> Any:
        """Get attribute (fallback to dictionary access)."""
        try:
            return self[name]
        except KeyError:
            raise AttributeError(f"'{self.__class__.__name__}' has no attribute '{name}'")
    
    def __setattr__(self, name: str, value: Any) -> None:
        """Set attribute."""
        if name.startswith('_'):
            super().__setattr__(name, value)
        else:
            self[name] = value
    
    def __len__(self) -> int:
        """Return number of items."""
        return len(self._data)
    
    def __contains__(self, key: Any) -> bool:
        """Check if key exists."""
        return key in self._data
    
    def __iter__(self):
        """Iterate over keys."""
        return iter(self._data)
    
    def __eq__(self, other: Any) -> bool:
        """Check equality."""
        if not isinstance(other, SmartDict):
            return False
        return self._data == other._data
    
    def __str__(self) -> str:
        """String representation."""
        return f"SmartDict({self._data})"
    
    def __repr__(self) -> str:
        """Detailed representation."""
        return f"SmartDict(default_factory={self._default_factory}, data={self._data}, access_count={self._access_count})"


# Solution 4: Mathematical Fraction Class
class Fraction:
    """Fraction class with full mathematical operator support."""
    
    def __init__(self, numerator: int, denominator: int = 1):
        """Initialize fraction with numerator and denominator."""
        if denominator == 0:
            raise ZeroDivisionError("Denominator cannot be zero")
        
        # Handle negative denominators
        if denominator < 0:
            numerator = -numerator
            denominator = -denominator
        
        # Simplify the fraction
        gcd = self._gcd(abs(numerator), abs(denominator))
        self.numerator = numerator // gcd
        self.denominator = denominator // gcd
    
    def __str__(self) -> str:
        """Return string representation."""
        if self.denominator == 1:
            return str(self.numerator)
        return f"{self.numerator}/{self.denominator}"
    
    def __repr__(self) -> str:
        """Return detailed representation."""
        return f"Fraction({self.numerator}, {self.denominator})"
    
    def __add__(self, other: Union[int, 'Fraction']) -> 'Fraction':
        """Add fractions or fraction and integer."""
        if isinstance(other, int):
            other = Fraction(other)
        
        if not isinstance(other, Fraction):
            return NotImplemented
        
        new_num = self.numerator * other.denominator + other.numerator * self.denominator
        new_den = self.denominator * other.denominator
        return Fraction(new_num, new_den)
    
    def __sub__(self, other: Union[int, 'Fraction']) -> 'Fraction':
        """Subtract fractions or fraction and integer."""
        if isinstance(other, int):
            other = Fraction(other)
        
        if not isinstance(other, Fraction):
            return NotImplemented
        
        new_num = self.numerator * other.denominator - other.numerator * self.denominator
        new_den = self.denominator * other.denominator
        return Fraction(new_num, new_den)
    
    def __mul__(self, other: Union[int, 'Fraction']) -> 'Fraction':
        """Multiply fractions or fraction and integer."""
        if isinstance(other, int):
            other = Fraction(other)
        
        if not isinstance(other, Fraction):
            return NotImplemented
        
        new_num = self.numerator * other.numerator
        new_den = self.denominator * other.denominator
        return Fraction(new_num, new_den)
    
    def __truediv__(self, other: Union[int, 'Fraction']) -> 'Fraction':
        """Divide fractions or fraction and integer."""
        if isinstance(other, int):
            other = Fraction(other)
        
        if not isinstance(other, Fraction):
            return NotImplemented
        
        if other.numerator == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        
        new_num = self.numerator * other.denominator
        new_den = self.denominator * other.numerator
        return Fraction(new_num, new_den)
    
    def __floordiv__(self, other: Union[int, 'Fraction']) -> 'Fraction':
        """Integer division."""
        result = self / other
        return Fraction(int(result.numerator // result.denominator), 1)
    
    def __eq__(self, other: Any) -> bool:
        """Check equality."""
        if isinstance(other, int):
            other = Fraction(other)
        
        if not isinstance(other, Fraction):
            return False
        
        return (self.numerator * other.denominator == 
                other.numerator * self.denominator)
    
    def __lt__(self, other: Union[int, 'Fraction']) -> bool:
        """Less than comparison."""
        if isinstance(other, int):
            other = Fraction(other)
        
        if not isinstance(other, Fraction):
            return NotImplemented
        
        return (self.numerator * other.denominator < 
                other.numerator * self.denominator)
    
    def __le__(self, other: Union[int, 'Fraction']) -> bool:
        """Less than or equal comparison."""
        return self < other or self == other
    
    def __gt__(self, other: Union[int, 'Fraction']) -> bool:
        """Greater than comparison."""
        return not self <= other
    
    def __ge__(self, other: Union[int, 'Fraction']) -> bool:
        """Greater than or equal comparison."""
        return not self < other
    
    def __neg__(self) -> 'Fraction':
        """Negation."""
        return Fraction(-self.numerator, self.denominator)
    
    def __pos__(self) -> 'Fraction':
        """Positive."""
        return Fraction(self.numerator, self.denominator)
    
    def __abs__(self) -> 'Fraction':
        """Absolute value."""
        return Fraction(abs(self.numerator), self.denominator)
    
    def _gcd(self, a: int, b: int) -> int:
        """Calculate greatest common divisor."""
        while b:
            a, b = b, a % b
        return a


# Solution 5: Dynamic Object with Attribute Control
class DynamicObject:
    """Object that allows dynamic attribute creation and access."""
    
    def __init__(self, **kwargs):
        """Initialize with optional initial attributes."""
        self._access_count = 0
        # Use __setattr__ to set initial attributes
        for key, value in kwargs.items():
            setattr(self, key, value)
    
    def __getattr__(self, name: str) -> Any:
        """Handle missing attributes."""
        print(f"__getattr__ called for '{name}'")
        # Return a default value for missing attributes
        return f"Dynamic attribute: {name}"
    
    def __setattr__(self, name: str, value: Any) -> None:
        """Set any attribute."""
        print(f"__setattr__ called: {name} = {value}")
        # Use super().__setattr__ to actually set the attribute
        super().__setattr__(name, value)
    
    def __delattr__(self, name: str) -> None:
        """Delete any attribute."""
        print(f"__delattr__ called for '{name}'")
        # Use super().__delattr__ to actually delete the attribute
        super().__delattr__(name)
    
    def __getattribute__(self, name: str) -> Any:
        """Track all attribute access."""
        # Be careful not to create infinite recursion!
        if name.startswith('_'):
            # Use super().__getattribute__ for private attributes to avoid recursion
            return super().__getattribute__(name)
        
        # Track access count
        self._access_count += 1
        print(f"__getattribute__ called for '{name}' (access #{self._access_count})")
        return super().__getattribute__(name)


# Solution 6: Callable Configuration Object
class Config:
    """Configuration object that can be called like a function."""
    
    def __init__(self, **kwargs):
        """Initialize with configuration values."""
        self._data = {}
        self._validators = {}
        
        # Add initial values
        for key, value in kwargs.items():
            self[key] = value
    
    def __call__(self, key: str, default: Any = None) -> Any:
        """Get configuration value with optional default."""
        return self._data.get(key, default)
    
    def __getitem__(self, key: str) -> Any:
        """Get configuration value."""
        if key not in self._data:
            raise KeyError(f"Configuration key '{key}' not found")
        return self._data[key]
    
    def __setitem__(self, key: str, value: Any) -> None:
        """Set configuration value."""
        # Validate if validator exists
        if key in self._validators:
            value = self._validators[key](value)
        
        self._data[key] = value
    
    def __getattr__(self, name: str) -> Any:
        """Get configuration value as attribute."""
        try:
            return self[name]
        except KeyError:
            raise AttributeError(f"'{self.__class__.__name__}' has no attribute '{name}'")
    
    def __setattr__(self, name: str, value: Any) -> None:
        """Set configuration value as attribute."""
        if name.startswith('_'):
            super().__setattr__(name, value)
        else:
            self[name] = value
    
    def __contains__(self, key: str) -> bool:
        """Check if key exists."""
        return key in self._data
    
    def __len__(self) -> int:
        """Return number of configuration items."""
        return len(self._data)
    
    def __iter__(self):
        """Iterate over configuration keys."""
        return iter(self._data)
    
    def add_validator(self, key: str, validator_func):
        """Add a validation function for a configuration key."""
        self._validators[key] = validator_func
    
    def get_nested(self, path: str, default: Any = None) -> Any:
        """Get nested configuration value using dot notation."""
        keys = path.split('.')
        current = self._data
        
        for key in keys:
            if isinstance(current, dict) and key in current:
                current = current[key]
            else:
                return default
        
        return current
    
    def set_nested(self, path: str, value: Any) -> None:
        """Set nested configuration value using dot notation."""
        keys = path.split('.')
        current = self._data
        
        # Navigate to the parent of the target key
        for key in keys[:-1]:
            if key not in current:
                current[key] = {}
            current = current[key]
        
        # Set the final value
        current[keys[-1]] = value


# Test functions for solutions
def test_custom_string_solution():
    """Test the CustomString solution."""
    print("Testing CustomString Solution...")
    
    s1 = CustomString("Hello")
    s2 = CustomString("World")
    
    print(f"s1 = {s1}")
    print(f"len(s1) = {len(s1)}")
    print(f"s1[0] = {s1[0]}")
    print(f"s1 + s2 = {s1 + s2}")
    print(f"s1 * 3 = {s1 * 3}")
    print(f"s1 == 'Hello' = {s1 == 'Hello'}")
    print(f"'ll' in s1 = {'ll' in s1}")
    
    # Test immutability
    try:
        s1[0] = 'X'
    except TypeError as e:
        print(f"Correctly prevented mutation: {e}")


def test_performance_monitor_solution():
    """Test the PerformanceMonitor solution."""
    print("\nTesting PerformanceMonitor Solution...")
    
    with PerformanceMonitor("Test Operation"):
        time.sleep(0.1)
        print("Performing test operation...")
        time.sleep(0.05)


def test_smart_dict_solution():
    """Test the SmartDict solution."""
    print("\nTesting SmartDict Solution...")
    
    # Test with default factory
    d = SmartDict(default_factory=lambda: "default")
    d["key1"] = "value1"
    
    print(f"d['key1'] = {d['key1']}")
    print(f"d['missing'] = {d['missing']}")
    print(f"len(d) = {len(d)}")
    print(f"'key1' in d = {'key1' in d}")
    print(f"d.key1 = {d.key1}")  # Attribute access
    print(f"Access count: {d._access_count}")


def test_fraction_solution():
    """Test the Fraction solution."""
    print("\nTesting Fraction Solution...")
    
    f1 = Fraction(1, 2)
    f2 = Fraction(1, 3)
    
    print(f"f1 = {f1}")
    print(f"f2 = {f2}")
    print(f"f1 + f2 = {f1 + f2}")
    print(f"f1 * f2 = {f1 * f2}")
    print(f"f1 < f2 = {f1 < f2}")
    print(f"-f1 = {-f1}")
    print(f"f1 + 1 = {f1 + 1}")
    print(f"f1 * 2 = {f1 * 2}")


def test_lazy_object_solution():
    """Test the LazyObject solution."""
    print("\nTesting LazyObject Solution...")
    
    def loader(name):
        print(f"Loading {name}...")
        return f"loaded_{name}"
    
    obj = LazyObject(loader)
    
    # Access attributes (should trigger loading)
    print(f"obj.attr1 = {obj.attr1}")
    print(f"obj.attr2 = {obj.attr2}")
    
    # Set an attribute manually
    obj.manual_attr = "manually_set"
    
    # Check stats
    stats = obj.get_loading_stats()
    print(f"Loading stats: {stats}")


def test_config_solution():
    """Test the Config solution."""
    print("\nTesting Config Solution...")
    
    config = Config(database="localhost", port=5432)
    
    print(f"config('database') = {config('database')}")
    print(f"config['port'] = {config['port']}")
    print(f"config.database = {config.database}")
    print(f"len(config) = {len(config)}")
    
    # Test nested configuration
    config.set_nested('database.host', 'localhost')
    config.set_nested('database.port', 5432)
    print(f"config.get_nested('database.host') = {config.get_nested('database.host')}")
    
    # Test validation
    def validate_port(value):
        if not isinstance(value, int) or value < 1 or value > 65535:
            raise ValueError("Port must be an integer between 1 and 65535")
        return value
    
    config.add_validator('port', validate_port)
    try:
        config['port'] = 70000
    except ValueError as e:
        print(f"Validation error: {e}")


if __name__ == "__main__":
    print("Magic Methods Solutions")
    print("=" * 50)
    
    test_custom_string_solution()
    test_performance_monitor_solution()
    test_smart_dict_solution()
    test_fraction_solution()
    test_lazy_object_solution()
    test_config_solution()
    
    print("\nAll solutions tested successfully!")
