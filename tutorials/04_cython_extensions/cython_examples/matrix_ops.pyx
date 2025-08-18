# cython: language_level=3
# distutils: language=c

"""
Example 2: Matrix Addition

This example demonstrates matrix operations with Cython.
Students will implement matrix addition using Cython and Python.
"""

import numpy as np
cimport numpy as np

# Type definitions
ctypedef np.float64_t DTYPE_t

def matrix_add_cython(np.ndarray[DTYPE_t, ndim=2] A, 
                     np.ndarray[DTYPE_t, ndim=2] B):
    """
    Matrix addition using Cython with type annotations.
    
    Args:
        A: First matrix (m x n)
        B: Second matrix (m x n)
        
    Returns:
        Result matrix C = A + B (m x n)
    """
    cdef int rows = A.shape[0]
    cdef int cols = A.shape[1]
    cdef int i, j
    
    # Check dimensions
    if B.shape[0] != rows or B.shape[1] != cols:
        raise ValueError("Matrix dimensions must match")
    
    # Create result matrix
    cdef np.ndarray[DTYPE_t, ndim=2] C = np.zeros((rows, cols), dtype=np.float64)
    
    # Manual addition with type annotations
    for i in range(rows):
        for j in range(cols):
            C[i, j] = A[i, j] + B[i, j]
    
    return C

def matrix_add_python(np.ndarray[DTYPE_t, ndim=2] A, 
                     np.ndarray[DTYPE_t, ndim=2] B):
    """
    Matrix addition using pure Python/NumPy for comparison.
    
    Args:
        A: First matrix (m x n)
        B: Second matrix (m x n)
        
    Returns:
        Result matrix C = A + B (m x n)
    """
    return A + B

def matrix_add_cython_manual(np.ndarray[DTYPE_t, ndim=2] A, 
                           np.ndarray[DTYPE_t, ndim=2] B):
    """
    Matrix addition implemented directly in Cython.
    
    Args:
        A: First matrix (m x n)
        B: Second matrix (m x n)
        
    Returns:
        Result matrix C = A + B (m x n)
    """
    cdef int rows = A.shape[0]
    cdef int cols = A.shape[1]
    cdef int i, j
    
    # Check dimensions
    if B.shape[0] != rows or B.shape[1] != cols:
        raise ValueError("Matrix dimensions must match")
    
    # Create result matrix
    cdef np.ndarray[DTYPE_t, ndim=2] C = np.zeros((rows, cols), dtype=np.float64)
    
    # Manual addition
    for i in range(rows):
        for j in range(cols):
            C[i, j] = A[i, j] + B[i, j]
    
    return C

# Utility functions for testing
def create_test_matrices(int rows, int cols):
    """Create test matrices for matrix addition."""
    A = np.random.rand(rows, cols).astype(np.float64)
    B = np.random.rand(rows, cols).astype(np.float64)
    return A, B

def verify_matrix_addition(np.ndarray[DTYPE_t, ndim=2] A, 
                          np.ndarray[DTYPE_t, ndim=2] B,
                          np.ndarray[DTYPE_t, ndim=2] C):
    """
    Verify that C = A + B is correct.
    
    Args:
        A: First matrix
        B: Second matrix  
        C: Result matrix
        
    Returns:
        True if C = A + B, False otherwise
    """
    expected = A + B
    return np.allclose(C, expected, rtol=1e-10, atol=1e-10)
