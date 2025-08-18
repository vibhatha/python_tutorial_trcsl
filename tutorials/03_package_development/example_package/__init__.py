"""
Example Package - A demonstration of proper Python package structure.

This package shows how to organize code for distribution and reuse.
"""

__version__ = "0.1.0"
__author__ = "Your Name" # replace with your name
__email__ = "your.email@example.com" # replace with your email

# Import main modules for easy access
from .calculator import Calculator
from .geometry import Circle, Rectangle
from .utils import format_number, validate_number

__all__ = [
    'Calculator',
    'Circle',
    'Rectangle',
    'format_number',
    'validate_number',
    '__version__',
    '__author__',
    '__email__'
]
