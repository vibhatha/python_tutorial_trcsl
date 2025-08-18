"""
Core Magic Methods - Object Lifecycle and Basic Behavior

This module demonstrates the fundamental magic methods that control
object creation, representation, comparison, and callable behavior.
"""

import time
from typing import Any, Dict, List


class Person:
    """Example class demonstrating core magic methods."""
    
    def __new__(cls, name: str, age: int, **kwargs):
        """Called before __init__ to create the object instance."""
        print(f"Creating new Person instance for {name}")
        # You can modify the creation process here
        if age < 0:
            raise ValueError("Age cannot be negative")
        return super().__new__(cls)
    
    def __init__(self, name: str, age: int, **kwargs):
        """Initialize the object after creation."""
        self.name = name
        self.age = age
        self.created_at = time.time()
        print(f"Initialized Person: {name}, age {age}")
    
    def __del__(self):
        """Called when the object is about to be destroyed."""
        print(f"Destroying Person: {self.name}")
    
    def __str__(self) -> str:
        """User-friendly string representation."""
        return f"Person(name='{self.name}', age={self.age})"
    
    def __repr__(self) -> str:
        """Developer-friendly string representation for debugging."""
        return f"Person(name='{self.name}', age={self.age}, created_at={self.created_at})"
    
    def __eq__(self, other: Any) -> bool:
        """Define equality comparison."""
        if not isinstance(other, Person):
            return False
        return self.name == other.name and self.age == other.age
    
    def __lt__(self, other: 'Person') -> bool:
        """Define less-than comparison (for sorting)."""
        if not isinstance(other, Person):
            return NotImplemented
        return self.age < other.age
    
    def __hash__(self) -> int:
        """Define hash value for the object."""
        return hash((self.name, self.age))
    
    def __call__(self, greeting: str = "Hello") -> str:
        """Make the object callable like a function."""
        return f"{greeting}, I'm {self.name} and I'm {self.age} years old!"


class CallableCounter:
    """Example of a callable object that maintains state."""
    
    def __init__(self, start: int = 0):
        self.count = start
    
    def __call__(self, increment: int = 1) -> int:
        """Increment and return the current count."""
        self.count += increment
        return self.count


class SmartList:
    """Example of a list-like object with custom behavior."""
    
    def __init__(self, items: List[Any] = None):
        self._items = items or []
        self._access_count = 0
    
    def __str__(self) -> str:
        return f"SmartList({self._items})"
    
    def __repr__(self) -> str:
        return f"SmartList(items={self._items}, access_count={self._access_count})"
    
    def __len__(self) -> int:
        return len(self._items)
    
    def __getitem__(self, index: int) -> Any:
        """Custom item access with tracking."""
        self._access_count += 1
        return self._items[index]
    
    def __setitem__(self, index: int, value: Any) -> None:
        """Custom item assignment."""
        self._items[index] = value
    
    def append(self, item: Any) -> None:
        self._items.append(item)


def demonstrate_core_magic_methods():
    """Demonstrate all core magic methods in action."""
    
    print("=== Core Magic Methods Demonstration ===\n")
    
    # 1. Object Lifecycle (__new__, __init__, __del__)
    print("1. Object Lifecycle:")
    person1 = Person("Alice", 30)
    person2 = Person("Bob", 25)
    print(f"Created: {person1}")
    print(f"Created: {person2}")
    print()
    
    # 2. String Representation (__str__, __repr__)
    print("2. String Representation:")
    print(f"str(person1): {str(person1)}")
    print(f"repr(person1): {repr(person1)}")
    print()
    
    # 3. Comparison and Hashing (__eq__, __lt__, __hash__)
    print("3. Comparison and Hashing:")
    person3 = Person("Alice", 30)  # Same as person1
    print(f"person1 == person3: {person1 == person3}")
    print(f"person1 == person2: {person1 == person2}")
    print(f"person1 < person2: {person1 < person2}")
    print(f"Hash of person1: {hash(person1)}")
    print(f"Hash of person3: {hash(person3)}")
    print()
    
    # 4. Callable Objects (__call__)
    print("4. Callable Objects:")
    print(f"person1(): {person1()}")
    print(f"person1('Hi'): {person1('Hi')}")
    
    counter = CallableCounter(10)
    print(f"counter(): {counter()}")
    print(f"counter(5): {counter(5)}")
    print(f"counter(): {counter()}")
    print()
    
    # 5. Custom Container Behavior
    print("5. Custom Container Behavior:")
    smart_list = SmartList([1, 2, 3, 4, 5])
    print(f"smart_list: {smart_list}")
    print(f"Length: {len(smart_list)}")
    print(f"First item: {smart_list[0]}")
    smart_list[1] = 99
    print(f"After modification: {smart_list}")
    print(f"Access count: {smart_list._access_count}")
    print()
    
    # 6. Error Handling
    print("6. Error Handling:")
    try:
        invalid_person = Person("Invalid", -5)
    except ValueError as e:
        print(f"Caught error: {e}")
    print()


def demonstrate_sorting_and_containers():
    """Demonstrate how magic methods enable sorting and container operations."""
    
    print("=== Sorting and Container Operations ===\n")
    
    # Create a list of people
    people = [
        Person("Charlie", 35),
        Person("Alice", 30),
        Person("Bob", 25),
        Person("Diana", 40)
    ]
    
    print("Original order:")
    for person in people:
        print(f"  {person}")
    
    # Sort by age (uses __lt__)
    # 
    # How Python's sorting works with __lt__:
    # 1. Python's sorted() function uses a sorting algorithm.
    # 2. During sorting, Python compares objects using the < operator
    # 3. The < operator calls the __lt__ magic method on the left object
    # 4. For each comparison: person1 < person2 calls person1.__lt__(person2)
    # 5. Our Person.__lt__ method compares by age: self.age < other.age
    # 6. This means people are sorted from youngest to oldest
    # 7. If __lt__ returns NotImplemented, Python tries other comparison methods
    # 8. The sorting algorithm automatically handles all the comparison logic
    #
    # Example of what happens during sorting:
    # - Compare Person("Bob", 25) < Person("Alice", 30) → 25 < 30 → True
    # - Compare Person("Alice", 30) < Person("Charlie", 35) → 30 < 35 → True
    # - Result: Bob(25) comes before Alice(30) comes before Charlie(35)
    sorted_people = sorted(people)
    print("\nSorted by age:")
    for person in sorted_people:
        print(f"  {person}")
    
    # Use in sets (uses __hash__ and __eq__)
    people_set = set(people)
    print(f"\nUnique people in set: {len(people_set)}")
    
    # Use as dictionary keys (uses __hash__ and __eq__)
    people_dict = {person: f"ID_{person.name}" for person in people}
    print(f"People dictionary: {people_dict}")


if __name__ == "__main__":
    demonstrate_core_magic_methods()
    demonstrate_sorting_and_containers()
    
    # Clean up
    print("\n=== Cleanup ===")
    print("Objects will be destroyed when they go out of scope...")
