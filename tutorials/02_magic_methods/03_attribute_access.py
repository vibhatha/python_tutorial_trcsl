"""
Attribute Access - Dynamic Attributes

This module demonstrates how to control attribute access using magic methods
like __getattr__, __setattr__, __delattr__, and __getattribute__.
"""

from typing import Any


class DynamicObject:
    """Object that allows dynamic attribute creation and access."""
    
    def __init__(self, **kwargs):
        # Use __setattr__ to set initial attributes
        for key, value in kwargs.items():
            setattr(self, key, value)
    
    def __getattr__(self, name: str) -> Any:
        """Called when attribute is not found through normal lookup."""
        print(f"__getattr__ called for '{name}'")
        # Return a default value or raise AttributeError
        return f"Dynamic attribute: {name}"
    
    def __setattr__(self, name: str, value: Any) -> None:
        """Called for all attribute assignments."""
        print(f"__setattr__ called: {name} = {value}")
        # Use super().__setattr__ to actually set the attribute
        super().__setattr__(name, value)
    
    def __delattr__(self, name: str) -> None:
        """Called when an attribute is deleted."""
        print(f"__delattr__ called for '{name}'")
        # Use super().__delattr__ to actually delete the attribute
        super().__delattr__(name)
    
    def __getattribute__(self, name: str) -> Any:
        """Called for all attribute access (including existing attributes)."""
        # Be careful not to create infinite recursion!
        if name.startswith('_'):
            # Use super().__getattribute__ for private attributes to avoid recursion
            return super().__getattribute__(name)
        
        print(f"__getattribute__ called for '{name}'")
        return super().__getattribute__(name)


def demonstrate_dynamic_attributes():
    """Demonstrate dynamic attribute access."""
    
    print("=== Dynamic Attribute Access ===\n")
    
    # Create a dynamic object
    obj = DynamicObject(x=10, y=20)
    
    print("Accessing existing attributes:")
    print(f"obj.x = {obj.x}")
    print(f"obj.y = {obj.y}")
    
    print("\nAccessing non-existent attributes:")
    print(f"obj.unknown = {obj.unknown}")
    print(f"obj.dynamic_attr = {obj.dynamic_attr}")
    
    print("\nSetting new attributes:")
    obj.new_attr = "Hello"
    obj.z = 30
    
    print("\nDeleting attributes:")
    del obj.x
    print(f"After deletion, obj.x = {obj.x}")


if __name__ == "__main__":
    demonstrate_dynamic_attributes()
    
    print("\n=== Dynamic Attribute Access Demonstration Complete ===")
