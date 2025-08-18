"""
Tests for geometry module.
"""

import pytest
import math
from example_package.geometry import Circle, Rectangle

class TestCircle:
    def test_circle_creation(self):
        """Test circle creation."""
        circle = Circle(5)
        assert circle.radius == 5
    
    def test_circle_invalid_radius(self):
        """Test circle with invalid radius."""
        with pytest.raises(ValueError, match="Radius must be positive"):
            Circle(0)
        with pytest.raises(ValueError, match="Radius must be positive"):
            Circle(-1)
    
    def test_circle_area(self):
        """Test circle area calculation."""
        circle = Circle(3)
        expected_area = math.pi * 3 ** 2
        assert abs(circle.area() - expected_area) < 1e-10
    
    def test_circle_circumference(self):
        """Test circle circumference calculation."""
        circle = Circle(4)
        expected_circumference = 2 * math.pi * 4
        assert abs(circle.circumference() - expected_circumference) < 1e-10
    
    def test_circle_diameter(self):
        """Test circle diameter calculation."""
        circle = Circle(7)
        assert circle.diameter() == 14
    
    def test_circle_string_representation(self):
        """Test circle string representation."""
        circle = Circle(7)
        assert str(circle) == "Circle(radius=7)"
        assert repr(circle) == "Circle(radius=7)"

class TestRectangle:
    def test_rectangle_creation(self):
        """Test rectangle creation."""
        rect = Rectangle(4, 6)
        assert rect.width == 4
        assert rect.height == 6
    
    def test_rectangle_invalid_dimensions(self):
        """Test rectangle with invalid dimensions."""
        with pytest.raises(ValueError, match="Width and height must be positive"):
            Rectangle(0, 5)
        with pytest.raises(ValueError, match="Width and height must be positive"):
            Rectangle(5, -2)
    
    def test_rectangle_area(self):
        """Test rectangle area calculation."""
        rect = Rectangle(5, 8)
        assert rect.area() == 40
    
    def test_rectangle_perimeter(self):
        """Test rectangle perimeter calculation."""
        rect = Rectangle(3, 7)
        assert rect.perimeter() == 20
    
    def test_rectangle_diagonal(self):
        """Test rectangle diagonal calculation."""
        rect = Rectangle(3, 4)
        assert rect.diagonal() == 5  # 3-4-5 triangle
    
    def test_rectangle_is_square(self):
        """Test square detection."""
        rect1 = Rectangle(5, 5)
        rect2 = Rectangle(4, 6)
        assert rect1.is_square() == True
        assert rect2.is_square() == False
    
    def test_rectangle_string_representation(self):
        """Test rectangle string representation."""
        rect = Rectangle(2, 9)
        assert str(rect) == "Rectangle(width=2, height=9)"
        assert repr(rect) == "Rectangle(width=2, height=9)"
