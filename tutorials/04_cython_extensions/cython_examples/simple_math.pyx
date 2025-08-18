# cython: language_level=3
# distutils: language=c

"""
Example 1: Simple C Integration

This example demonstrates how to write Cython code with type annotations
and memory management for better performance.
"""

# Import C standard library functions
from libc.stdlib cimport malloc, free
import numpy as np
cimport numpy as np

# Type definitions
ctypedef np.int32_t INT_t

def add_integers_cython(int a, int b):
    """
    Cython function that adds two integers with type annotations.
    This gets compiled to C for better performance.
    
    Args:
        a: First integer
        b: Second integer
        
    Returns:
        Sum of a and b
    """
    return a + b

def add_integers_python(a, b):
    """
    Pure Python implementation for comparison.
    This remains as interpreted Python code.
    
    Args:
        a: First integer
        b: Second integer
        
    Returns:
        Sum of a and b
    """
    return a + b

def sum_array_cython(np.ndarray[INT_t, ndim=1] arr):
    """
    Cython function that sums an array with type annotations.
    This demonstrates the real performance benefit of Cython.
    
    Args:
        arr: 1D numpy array of integers
        
    Returns:
        Sum of all elements
    """
    cdef int n = arr.shape[0]
    cdef int i
    cdef INT_t total = 0
    
    for i in range(n):
        total += arr[i]
    
    return total

def sum_array_python(arr):
    """
    Pure Python implementation for comparison.
    This uses Python's built-in sum() function.
    
    Args:
        arr: 1D numpy array of integers
        
    Returns:
        Sum of all elements
    """
    return sum(arr)

# Example of memory management with C
def create_int_array_cython(int size):
    """
    Create an array of integers using C memory allocation.
    
    Args:
        size: Size of the array
        
    Returns:
        List of integers
    """
    cdef int* arr = <int*>malloc(size * sizeof(int))
    cdef list result = []
    cdef int i
    
    if arr == NULL:
        raise MemoryError("Failed to allocate memory")
    
    try:
        # Fill array with values
        for i in range(size):
            arr[i] = i * i
        
        # Convert to Python list
        for i in range(size):
            result.append(arr[i])
        
        return result
    finally:
        free(arr)  # Always free memory!

def create_int_array_python(size):
    """
    Pure Python implementation for comparison.
    
    Args:
        size: Size of the array
        
    Returns:
        List of integers
    """
    return [i * i for i in range(size)]
