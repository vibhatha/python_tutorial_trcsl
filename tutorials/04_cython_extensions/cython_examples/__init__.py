"""
Cython Examples Package

Simple, focused examples demonstrating Cython integration.
"""

__version__ = "0.1.0"
__author__ = "Python Tutorial"

# Import compiled extensions (these will be available after compilation)
try:
    from . import simple_math
    from . import matrix_ops
    CYTHON_AVAILABLE = True
except ImportError:
    CYTHON_AVAILABLE = False
    print("⚠️  Cython extensions not compiled. Run 'python setup.py build_ext --inplace' first.")

__all__ = ['simple_math', 'matrix_ops', 'CYTHON_AVAILABLE']
