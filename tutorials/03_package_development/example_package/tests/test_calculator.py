"""
Tests for calculator module.
"""

import pytest
from example_package.calculator import Calculator

class TestCalculator:
    def setup_method(self):
        """Set up test fixtures."""
        self.calc = Calculator("TestCalc")
    
    def test_addition(self):
        """Test addition operation."""
        result = self.calc.add(5, 3)
        assert result == 8
    
    def test_subtraction(self):
        """Test subtraction operation."""
        result = self.calc.subtract(10, 4)
        assert result == 6
    
    def test_multiplication(self):
        """Test multiplication operation."""
        result = self.calc.multiply(6, 7)
        assert result == 42
    
    def test_division(self):
        """Test division operation."""
        result = self.calc.divide(15, 3)
        assert result == 5
    
    def test_division_by_zero(self):
        """Test division by zero raises error."""
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            self.calc.divide(10, 0)
    
    def test_power(self):
        """Test power operation."""
        result = self.calc.power(2, 8)
        assert result == 256
    
    def test_history(self):
        """Test calculation history."""
        self.calc.add(1, 2)
        self.calc.subtract(5, 3)
        history = self.calc.get_history()
        assert len(history) == 2
        assert "1 + 2 = 3" in history
        assert "5 - 3 = 2" in history
    
    def test_clear_history(self):
        """Test clearing calculation history."""
        self.calc.add(1, 1)
        self.calc.clear_history()
        assert len(self.calc.get_history()) == 0
    
    def test_string_representation(self):
        """Test string representation."""
        calc = Calculator("MyCalc")
        assert "MyCalc" in str(calc)
        assert "0 calculations" in str(calc)
    
    def test_repr_representation(self):
        """Test repr representation."""
        calc = Calculator("MyCalc")
        assert "Calculator" in repr(calc)
        assert "MyCalc" in repr(calc)
