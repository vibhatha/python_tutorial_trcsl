"""
Geometry module for basic geometric calculations.
"""

import math

class Circle:
    """A circle class for geometric calculations."""
    
    def __init__(self, radius):
        if radius <= 0:
            raise ValueError("Radius must be positive")
        self.radius = radius
    
    def area(self):
        """Calculate the area of the circle."""
        return math.pi * self.radius ** 2
    
    def circumference(self):
        """Calculate the circumference of the circle."""
        return 2 * math.pi * self.radius
    
    def diameter(self):
        """Calculate the diameter of the circle."""
        return 2 * self.radius
    
    def __str__(self):
        return f"Circle(radius={self.radius})"
    
    def __repr__(self):
        return f"Circle(radius={self.radius})"

class Rectangle:
    """A rectangle class for geometric calculations."""
    
    def __init__(self, width, height):
        if width <= 0 or height <= 0:
            raise ValueError("Width and height must be positive")
        self.width = width
        self.height = height
    
    def area(self):
        """Calculate the area of the rectangle."""
        return self.width * self.height
    
    def perimeter(self):
        """Calculate the perimeter of the rectangle."""
        return 2 * (self.width + self.height)
    
    def diagonal(self):
        """Calculate the diagonal length of the rectangle."""
        return math.sqrt(self.width ** 2 + self.height ** 2)
    
    def is_square(self):
        """Check if the rectangle is a square."""
        return self.width == self.height
    
    def __str__(self):
        return f"Rectangle(width={self.width}, height={self.height})"
    
    def __repr__(self):
        return f"Rectangle(width={self.width}, height={self.height})"
