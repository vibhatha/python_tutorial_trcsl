"""
Tests for utils module.
"""

import pytest
from example_package.utils import (
    format_number, 
    validate_number, 
    safe_divide, 
    is_prime, 
    factorial
)

class TestFormatNumber:
    def test_format_number_default_precision(self):
        """Test format_number with default precision."""
        assert format_number(3.14159) == 3.14
    
    def test_format_number_custom_precision(self):
        """Test format_number with custom precision."""
        assert format_number(3.14159, 3) == 3.142
        assert format_number(3.14159, 0) == 3.0
    
    def test_format_number_integer(self):
        """Test format_number with integers."""
        assert format_number(42) == 42.0
        assert format_number(42, 1) == 42.0

class TestValidateNumber:
    def test_validate_number_valid(self):
        """Test validate_number with valid numbers."""
        assert validate_number(42) == True
        assert validate_number(3.14) == True
        assert validate_number("42") == True
        assert validate_number("3.14") == True
    
    def test_validate_number_invalid(self):
        """Test validate_number with invalid values."""
        assert validate_number("not a number") == False
        assert validate_number([1, 2, 3]) == False
        assert validate_number(None) == False

class TestSafeDivide:
    def test_safe_divide_normal(self):
        """Test safe_divide with normal division."""
        assert safe_divide(10, 2) == 5.0
        assert safe_divide(10, 3) == 10/3
    
    def test_safe_divide_by_zero(self):
        """Test safe_divide with division by zero."""
        assert safe_divide(10, 0) == None
        assert safe_divide(10, 0, default=0) == 0
        assert safe_divide(10, 0, default="error") == "error"

class TestIsPrime:
    def test_is_prime_true(self):
        """Test is_prime with prime numbers."""
        assert is_prime(2) == True
        assert is_prime(3) == True
        assert is_prime(5) == True
        assert is_prime(7) == True
        assert is_prime(11) == True
        assert is_prime(13) == True
        assert is_prime(17) == True
        assert is_prime(19) == True
        assert is_prime(23) == True
    
    def test_is_prime_false(self):
        """Test is_prime with non-prime numbers."""
        assert is_prime(1) == False
        assert is_prime(4) == False
        assert is_prime(6) == False
        assert is_prime(8) == False
        assert is_prime(9) == False
        assert is_prime(10) == False
        assert is_prime(12) == False
        assert is_prime(15) == False
    
    def test_is_prime_edge_cases(self):
        """Test is_prime with edge cases."""
        assert is_prime(0) == False
        assert is_prime(-1) == False
        assert is_prime(-5) == False

class TestFactorial:
    def test_factorial_normal(self):
        """Test factorial with normal cases."""
        assert factorial(0) == 1
        assert factorial(1) == 1
        assert factorial(2) == 2
        assert factorial(3) == 6
        assert factorial(4) == 24
        assert factorial(5) == 120
        assert factorial(6) == 720
    
    def test_factorial_negative(self):
        """Test factorial with negative numbers."""
        with pytest.raises(ValueError, match="Factorial is not defined for negative numbers"):
            factorial(-1)
        with pytest.raises(ValueError, match="Factorial is not defined for negative numbers"):
            factorial(-5)
