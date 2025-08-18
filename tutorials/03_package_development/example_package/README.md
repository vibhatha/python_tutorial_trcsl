# Example Package

A demonstration of proper Python package structure with mathematical utilities.

## Installation

```bash
# Install in development mode
pip install -e .

# Install with development dependencies
pip install -e ".[dev]"

# Install with documentation dependencies
pip install -e ".[docs]"
```

## Usage

### Calculator

```python
from example_package import Calculator

# Create a calculator
calc = Calculator("MyCalc")

# Perform calculations
result = calc.add(10, 5)
print(result)  # 15

result = calc.multiply(6, 7)
print(result)  # 42

result = calc.power(2, 8)
print(result)  # 256

# View calculation history
print(calc.get_history())
# ['10 + 5 = 15', '6 * 7 = 42', '2 ^ 8 = 256']
```

### Geometry

```python
from example_package import Circle, Rectangle

# Create geometric shapes
circle = Circle(5)
print(f"Circle area: {circle.area():.2f}")  # 78.54
print(f"Circle circumference: {circle.circumference():.2f}")  # 31.42

rect = Rectangle(4, 6)
print(f"Rectangle area: {rect.area()}")  # 24
print(f"Rectangle perimeter: {rect.perimeter()}")  # 20
print(f"Is square? {rect.is_square()}")  # False
```

### Utility Functions

```python
from example_package import format_number, is_prime, factorial

# Format numbers
print(format_number(3.14159, 3))  # 3.142

# Check if number is prime
print(is_prime(17))  # True
print(is_prime(24))  # False

# Calculate factorial
print(factorial(5))  # 120
```

## Development

```bash
# Run tests
pytest

# Run tests with coverage
pytest --cov=example_package

# Format code
black .

# Lint code
flake8 .

# Type checking
mypy .

# Build package
python -m build
```

## Package Structure

```
example_package/
├── __init__.py          # Package initialization
├── calculator.py        # Calculator class
├── geometry.py          # Circle and Rectangle classes
├── utils.py            # Utility functions
├── pyproject.toml      # Package configuration
├── README.md           # This file
└── tests/              # Test files
    ├── __init__.py
    ├── test_calculator.py
    ├── test_geometry.py
    └── test_utils.py
```

## Features

- **Calculator**: Basic mathematical operations with history tracking
- **Geometry**: Circle and Rectangle classes with area/perimeter calculations
- **Utilities**: Number formatting, prime checking, factorial calculation
- **Modern Packaging**: Uses pyproject.toml for configuration
- **Testing**: Comprehensive test suite with pytest
- **Code Quality**: Black formatting, flake8 linting, mypy type checking

## License

MIT License - see LICENSE file for details.
