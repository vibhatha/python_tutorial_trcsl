# Package Development Example

This module demonstrates how to create a proper Python package with a complete example that includes:

## 📦 What's Included

The `example_package` contains:

- **Calculator**: A class with basic math operations and history tracking
- **Geometry**: Circle and Rectangle classes for geometric calculations  
- **Utils**: Helper functions for number formatting, validation, and math operations
- **Tests**: Complete test suite using pytest
- **Build Configuration**: Modern `pyproject.toml` setup

## 🚀 Quick Start

### 1. Create a Virtual Environment

First, create a virtual environment to isolate your package development:

```bash
# Create a virtual environment
python -m venv package_env

# Activate the virtual environment
# On macOS/Linux:
source package_env/bin/activate
# On Windows:
# package_env\Scripts\activate
```

**Why use a virtual environment?**
- **Isolation**: Prevents conflicts between package dependencies and your system Python
- **Clean testing**: Ensures your package works with a fresh Python environment
- **Dependency management**: Makes it easy to see exactly what your package needs
- **Reproducibility**: Others can recreate the same environment easily

### 2. Install in Development Mode

Navigate to the example package directory and install it in development mode:

```bash
cd tutorials/03_package_development/example_package
pip install -e .
```

This installs the package in "editable" mode, so changes to the source code are immediately available.

### 3. Install with Development Dependencies

To also install testing and development tools:

```bash
pip install -e ".[dev]"
```

### 4. Run Tests

```bash
pytest
```

## 💻 How to Use the Package

Once installed, you can use the package like this:

```python
# Import the main classes and functions
from example_package import Calculator, Circle, Rectangle, format_number

# Use the calculator
calc = Calculator("My Calculator")
result = calc.add(5, 3)
print(f"5 + 3 = {result}")
print(f"History: {calc.get_history()}")

# Work with geometry
circle = Circle(5)
print(f"Circle area: {format_number(circle.area())}")
print(f"Circle circumference: {format_number(circle.circumference())}")

rectangle = Rectangle(4, 6)
print(f"Rectangle area: {rectangle.area()}")
print(f"Is square? {rectangle.is_square()}")

# Use utility functions
from example_package import is_prime, factorial
print(f"Is 17 prime? {is_prime(17)}")
print(f"5! = {factorial(5)}")
```

## 📁 Package Structure

```
example_package/
├── __init__.py          # Package initialization and exports
├── calculator.py        # Calculator class with history
├── geometry.py          # Circle and Rectangle classes
├── utils.py            # Utility functions
├── pyproject.toml      # Build configuration
├── README.md           # Package documentation
└── tests/              # Test suite
    ├── test_calculator.py
    ├── test_geometry.py
    └── test_utils.py
```

## 🔧 Development Workflow

1. **Make changes** to the source code
2. **Run tests** to ensure everything works: `pytest`
3. **Format code** (if you have black installed): `black .`
4. **Check code quality** (if you have flake8 installed): `flake8 .`

Since the package is installed in editable mode, your changes are immediately available without reinstalling.

## 📚 Key Learning Points

- **Package Structure**: How to organize code into modules
- **`__init__.py`**: How to control what gets imported
- **`pyproject.toml`**: Modern Python packaging configuration
- **Development Mode**: How to install packages for development
- **Testing**: How to structure and run tests
- **Dependencies**: How to specify what your package needs

## 🎯 Next Steps

Try modifying the package:
- Add new methods to the Calculator class
- Create new geometric shapes
- Add more utility functions
- Write additional tests

The package is set up for easy experimentation and learning!
