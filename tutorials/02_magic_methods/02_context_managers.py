"""
Context Managers - Resource Management with Magic Methods

This module demonstrates how to implement context managers using
__enter__ and __exit__ magic methods for clean resource management.
"""

import time
import os
from typing import Any, Optional, TextIO
from contextlib import contextmanager


class FileManager:
    """Custom file manager that automatically closes files."""
    
    def __init__(self, filename: str, mode: str = 'r'):
        self.filename = filename
        self.mode = mode
        self.file: Optional[TextIO] = None
    
    def __enter__(self) -> TextIO:
        """Called when entering the context (with statement)."""
        print(f"Opening file: {self.filename}")
        self.file = open(self.filename, self.mode)
        return self.file
    
    def __exit__(self, exc_type: Optional[type], exc_val: Optional[Exception], 
                 exc_tb: Optional[Any]) -> bool:
        """Called when exiting the context, handles cleanup."""
        if self.file:
            print(f"Closing file: {self.filename}")
            self.file.close()
        
        # Return True to suppress exceptions, False to propagate them
        if exc_type is not None:
            print(f"Exception occurred: {exc_type.__name__}: {exc_val}")
            return False  # Let the exception propagate
        return True


class Timer:
    """Context manager for timing code execution."""
    
    def __init__(self, name: str = "Operation"):
        self.name = name
        self.start_time: Optional[float] = None
    
    def __enter__(self):
        """Start timing when entering context."""
        self.start_time = time.time()
        print(f"Starting {self.name}...")
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Calculate and display elapsed time."""
        if self.start_time:
            elapsed = time.time() - self.start_time
            print(f"{self.name} completed in {elapsed:.4f} seconds")
        
        # Don't suppress exceptions
        return False


class DatabaseConnection:
    """Simulated database connection with context management."""
    
    def __init__(self, host: str, port: int, database: str):
        self.host = host
        self.port = port
        self.database = database
        self.connected = False
        self.transaction_active = False
    
    def __enter__(self):
        """Connect to database when entering context."""
        print(f"Connecting to {self.database} at {self.host}:{self.port}")
        self.connected = True
        self.transaction_active = True
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Handle cleanup: rollback on exception, commit on success."""
        if self.transaction_active:
            if exc_type is not None:
                print("Rolling back transaction due to exception")
                self.rollback()
            else:
                print("Committing transaction")
                self.commit()
        
        if self.connected:
            print("Disconnecting from database")
            self.connected = False
        
        return False  # Don't suppress exceptions
    
    def execute(self, query: str):
        """Simulate executing a database query."""
        if not self.connected:
            raise RuntimeError("Not connected to database")
        print(f"Executing: {query}")
        return f"Result of: {query}"
    
    def commit(self):
        """Simulate committing a transaction."""
        print("Transaction committed")
        self.transaction_active = False
    
    def rollback(self):
        """Simulate rolling back a transaction."""
        print("Transaction rolled back")
        self.transaction_active = False


class ResourcePool:
    """Context manager for managing a pool of resources."""
    
    def __init__(self, pool_size: int = 3):
        self.pool_size = pool_size
        self.available_resources = list(range(pool_size))
        self.used_resources = []
    
    def __enter__(self):
        """Acquire a resource from the pool."""
        if not self.available_resources:
            raise RuntimeError("No resources available in pool")
        
        resource = self.available_resources.pop()
        self.used_resources.append(resource)
        print(f"Acquired resource {resource}")
        return resource
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Return the resource to the pool."""
        if self.used_resources:
            resource = self.used_resources.pop()
            self.available_resources.append(resource)
            print(f"Released resource {resource}")
        return False


class Indenter:
    """Context manager for automatic indentation in output."""
    
    def __init__(self, indent_size: int = 2):
        self.indent_size = indent_size
        self.level = 0
    
    def __enter__(self):
        """Increase indentation level."""
        self.level += 1
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Decrease indentation level."""
        self.level -= 1
        return False
    
    def print(self, text: str):
        """Print text with current indentation."""
        indent = " " * (self.level * self.indent_size)
        print(f"{indent}{text}")


# Using the contextlib decorator for simpler context managers
@contextmanager
def temporary_file(filename: str, content: str = ""):
    """Create a temporary file that's automatically cleaned up."""
    try:
        with open(filename, 'w') as f:
            f.write(content)
        print(f"Created temporary file: {filename}")
        yield filename
    finally:
        if os.path.exists(filename):
            os.remove(filename)
            print(f"Removed temporary file: {filename}")


@contextmanager
def suppress_exceptions(*exception_types):
    """Suppress specific types of exceptions."""
    try:
        yield
    except exception_types as e:
        print(f"Suppressed exception: {type(e).__name__}: {e}")


def demonstrate_file_management():
    """Demonstrate file management with context managers."""
    
    print("=== File Management ===\n")
    
    # Create a temporary file for demonstration
    test_content = "Hello, this is a test file!\nLine 2\nLine 3"
    
    # Using our custom FileManager
    with FileManager("test_file.txt", "w") as f:
        f.write(test_content)
    
    # Reading the file back
    with FileManager("test_file.txt", "r") as f:
        content = f.read()
        print(f"File content:\n{content}")
    
    # Clean up
    if os.path.exists("test_file.txt"):
        os.remove("test_file.txt")


def demonstrate_timing():
    """Demonstrate timing operations."""
    
    print("\n=== Timing Operations ===\n")
    
    with Timer("Data processing"):
        # Simulate some work
        time.sleep(0.1)
        print("Processing data...")
        time.sleep(0.05)
    
    with Timer("Network request"):
        time.sleep(0.2)
        print("Making network request...")


def demonstrate_database_operations():
    """Demonstrate database connection management."""
    
    print("\n=== Database Operations ===\n")
    
    # Successful transaction
    with DatabaseConnection("localhost", 5432, "myapp") as db:
        db.execute("SELECT * FROM users")
        db.execute("UPDATE users SET last_login = NOW()")
        print("Database operations completed successfully")
    
    print()
    
    # Failed transaction (exception)
    try:
        with DatabaseConnection("localhost", 5432, "myapp") as db:
            db.execute("SELECT * FROM users")
            raise ValueError("Simulated database error")
    except ValueError as e:
        print(f"Caught exception: {e}")


def demonstrate_resource_pool():
    """Demonstrate resource pool management."""
    
    print("\n=== Resource Pool Management ===\n")
    
    pool = ResourcePool(3)
    
    # Use multiple resources
    with pool as resource1:
        print(f"Using resource {resource1}")
        with pool as resource2:
            print(f"Using resource {resource2}")
            with pool as resource3:
                print(f"Using resource {resource3}")
                print("All resources in use")
    
    print("All resources released")


def demonstrate_indentation():
    """Demonstrate automatic indentation."""
    
    print("\n=== Automatic Indentation ===\n")
    
    indenter = Indenter()
    
    indenter.print("Starting process")
    with indenter:
        indenter.print("Step 1: Initialize")
        with indenter:
            indenter.print("Step 1.1: Load configuration")
            indenter.print("Step 1.2: Validate settings")
        indenter.print("Step 2: Process data")
        with indenter:
            indenter.print("Step 2.1: Read input")
            indenter.print("Step 2.2: Transform data")
            indenter.print("Step 2.3: Write output")
    indenter.print("Process completed")


def demonstrate_contextlib_decorators():
    """Demonstrate contextlib decorator usage."""
    
    print("\n=== Contextlib Decorators ===\n")
    
    # Temporary file
    with temporary_file("temp.txt", "This is temporary content") as filename:
        print(f"Working with file: {filename}")
        with open(filename, 'r') as f:
            print(f"Content: {f.read()}")
    
    # Exception suppression
    with suppress_exceptions(ValueError, TypeError):
        result = 10 / 0  # This would normally raise ZeroDivisionError
        print("This won't be reached")
    
    with suppress_exceptions(ValueError, TypeError):
        raise ValueError("This error will be suppressed")
    
    print("Exception suppression demonstration completed")


def demonstrate_nested_contexts():
    """Demonstrate nested context managers."""
    
    print("\n=== Nested Context Managers ===\n")
    
    with Timer("Complex operation"):
        with DatabaseConnection("localhost", 5432, "myapp") as db:
            with FileManager("output.log", "w") as log_file:
                db.execute("SELECT * FROM data")
                log_file.write("Database query executed\n")
                
                with Timer("Data processing"):
                    time.sleep(0.1)
                    log_file.write("Data processed\n")
                
                db.execute("UPDATE data SET processed = true")
                log_file.write("Database updated\n")


if __name__ == "__main__":
    demonstrate_file_management()
    demonstrate_timing()
    demonstrate_database_operations()
    demonstrate_resource_pool()
    demonstrate_indentation()
    demonstrate_contextlib_decorators()
    demonstrate_nested_contexts()
    
    print("\n=== All Demonstrations Complete ===")
