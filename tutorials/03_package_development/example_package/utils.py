"""
Utility functions for the example package.
"""

def format_number(number, precision=2):
    """Format a number with specified precision."""
    return round(number, precision)

def validate_number(value):
    """Validate that a value is a number."""
    try:
        float(value)
        return True
    except (ValueError, TypeError):
        return False

def safe_divide(a, b, default=None):
    """Safely divide two numbers with a default value on error."""
    try:
        return a / b
    except ZeroDivisionError:
        return default

def is_prime(n):
    """Check if a number is prime."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    
    for i in range(3, int(n ** 0.5) + 1, 2):
        if n % i == 0:
            return False
    return True

def factorial(n):
    """Calculate the factorial of a number."""
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    if n == 0 or n == 1:
        return 1
    
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result
