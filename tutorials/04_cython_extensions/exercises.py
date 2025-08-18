"""
Cython Extensions - Student Exercises

This file contains exercises for students to practice Cython development.
Complete these exercises to reinforce your understanding of Cython concepts.
"""

import time
import numpy as np

# Try to import compiled extensions for comparison
try:
    from cython_examples import simple_math, matrix_ops
    CYTHON_AVAILABLE = True
except ImportError:
    CYTHON_AVAILABLE = False
    print("⚠️  Cython extensions not available. Complete the exercises without them.")

class Exercise1:
    """
    Exercise 1: Extend the Simple Math Module
    
    Tasks:
    1. Add a function to multiply two integers
    2. Add a function to calculate factorial
    3. Add a function to find the maximum of an array
    4. Implement these in both C and Cython
    """
    
    @staticmethod
    def multiply_integers_python(a, b):
        """Python implementation of integer multiplication."""
        return a * b
    
    @staticmethod
    def factorial_python(n):
        """Python implementation of factorial."""
        if n < 0:
            raise ValueError("Factorial not defined for negative numbers")
        if n == 0 or n == 1:
            return 1
        result = 1
        for i in range(2, n + 1):
            result *= i
        return result
    
    @staticmethod
    def array_max_python(arr):
        """Python implementation of array maximum."""
        if not arr:
            raise ValueError("Array cannot be empty")
        return max(arr)
    
    @staticmethod
    def benchmark_simple_math():
        """Benchmark the simple math operations."""
        print("🔍 Benchmarking Simple Math Operations")
        print("=" * 50)
        
        # Test multiplication
        a, b = 12345, 67890
        print(f"\n📊 Multiplication: {a} * {b}")
        
        start = time.time()
        result_py = Exercise1.multiply_integers_python(a, b)
        time_py = time.time() - start
        
        print(f"Python result: {result_py} ({time_py:.8f}s)")
        
        # Test factorial
        n = 20
        print(f"\n📊 Factorial: {n}!")
        
        start = time.time()
        result_py = Exercise1.factorial_python(n)
        time_py = time.time() - start
        
        print(f"Python result: {result_py} ({time_py:.8f}s)")
        
        # Test array max
        arr = list(range(1000000))
        print(f"\n📊 Array Maximum (1M elements)")
        
        start = time.time()
        result_py = Exercise1.array_max_python(arr)
        time_py = time.time() - start
        
        print(f"Python result: {result_py} ({time_py:.6f}s)")

class Exercise2:
    """
    Exercise 2: Extend the Matrix Operations Module
    
    Tasks:
    1. Add matrix subtraction (A - B)
    2. Add scalar multiplication (c * A)
    3. Add matrix transpose
    4. Implement these in C, Cython, and Python
    """
    
    @staticmethod
    def matrix_subtract_python(A, B):
        """Python implementation of matrix subtraction."""
        return A - B
    
    @staticmethod
    def scalar_multiply_python(A, c):
        """Python implementation of scalar multiplication."""
        return c * A
    
    @staticmethod
    def matrix_transpose_python(A):
        """Python implementation of matrix transpose."""
        return A.T
    
    @staticmethod
    def create_test_matrix(rows, cols):
        """Create a test matrix."""
        return np.random.rand(rows, cols).astype(np.float64)
    
    @staticmethod
    def benchmark_matrix_ops():
        """Benchmark the matrix operations."""
        print("🔍 Benchmarking Matrix Operations")
        print("=" * 50)
        
        # Create test matrices
        rows, cols = 200, 200
        A = Exercise2.create_test_matrix(rows, cols)
        B = Exercise2.create_test_matrix(rows, cols)
        c = 2.5
        
        print(f"\n📊 Matrix Subtraction: {rows}x{cols}")
        
        start = time.time()
        result_py = Exercise2.matrix_subtract_python(A, B)
        time_py = time.time() - start
        
        print(f"Python/NumPy: {time_py:.6f}s")
        
        print(f"\n📊 Scalar Multiplication: {c} * A")
        
        start = time.time()
        result_py = Exercise2.scalar_multiply_python(A, c)
        time_py = time.time() - start
        
        print(f"Python/NumPy: {time_py:.6f}s")
        
        print(f"\n📊 Matrix Transpose: A^T")
        
        start = time.time()
        result_py = Exercise2.matrix_transpose_python(A)
        time_py = time.time() - start
        
        print(f"Python/NumPy: {time_py:.6f}s")

class Exercise3:
    """
    Exercise 3: Performance Analysis
    
    Tasks:
    1. Benchmark different matrix sizes
    2. Compare Python, Cython, and NumPy performance
    3. Create performance graphs
    """
    
    @staticmethod
    def benchmark_matrix_sizes():
        """Benchmark matrix operations with different sizes."""
        print("🔍 Benchmarking Matrix Sizes")
        print("=" * 50)
        
        sizes = [50, 100, 200, 500, 1000]
        
        for size in sizes:
            print(f"\n📊 Matrix size: {size}x{size}")
            
            # Create matrices
            A = np.random.rand(size, size).astype(np.float64)
            B = np.random.rand(size, size).astype(np.float64)
            
            # Benchmark addition
            start = time.time()
            result = A + B
            time_py = time.time() - start
            
            print(f"  NumPy addition: {time_py:.6f}s")
            
            # Benchmark multiplication
            start = time.time()
            result = np.dot(A, B)
            time_py = time.time() - start
            
            print(f"  NumPy multiplication: {time_py:.6f}s")

class Exercise4:
    """
    Exercise 4: Error Handling
    
    Tasks:
    1. Add proper error checking for matrix dimensions
    2. Handle memory allocation failures
    3. Add input validation
    """
    
    @staticmethod
    def validate_matrix_dimensions(A, B, operation="addition"):
        """Validate matrix dimensions for operations."""
        if A.shape != B.shape:
            raise ValueError(f"Matrix dimensions must match for {operation}: "
                           f"A{A.shape} vs B{B.shape}")
    
    @staticmethod
    def validate_scalar_multiply(A, c):
        """Validate inputs for scalar multiplication."""
        if not isinstance(c, (int, float)):
            raise TypeError(f"Scalar must be numeric, got {type(c)}")
    
    @staticmethod
    def safe_matrix_operation(A, B, operation_func):
        """Safely perform matrix operation with error handling."""
        try:
            Exercise4.validate_matrix_dimensions(A, B)
            return operation_func(A, B)
        except Exception as e:
            print(f"Error in matrix operation: {e}")
            return None

class Exercise5:
    """
    Exercise 5: Advanced Features
    
    Tasks:
    1. Implement matrix multiplication
    2. Add support for different data types
    3. Use OpenMP for parallel processing
    """
    
    @staticmethod
    def matrix_multiply_python(A, B):
        """Python implementation of matrix multiplication."""
        return np.dot(A, B)
    
    @staticmethod
    def matrix_multiply_manual(A, B):
        """Manual implementation of matrix multiplication."""
        m, n = A.shape
        n2, p = B.shape
        
        if n != n2:
            raise ValueError("Matrix dimensions incompatible for multiplication")
        
        result = np.zeros((m, p), dtype=A.dtype)
        
        for i in range(m):
            for j in range(p):
                for k in range(n):
                    result[i, j] += A[i, k] * B[k, j]
        
        return result
    
    @staticmethod
    def benchmark_multiplication():
        """Benchmark matrix multiplication methods."""
        print("🔍 Benchmarking Matrix Multiplication")
        print("=" * 50)
        
        sizes = [50, 100, 200]
        
        for size in sizes:
            print(f"\n📊 Matrix size: {size}x{size}")
            
            A = np.random.rand(size, size).astype(np.float64)
            B = np.random.rand(size, size).astype(np.float64)
            
            # NumPy multiplication
            start = time.time()
            result_np = Exercise5.matrix_multiply_python(A, B)
            time_np = time.time() - start
            
            # Manual multiplication
            start = time.time()
            result_manual = Exercise5.matrix_multiply_manual(A, B)
            time_manual = time.time() - start
            
            print(f"  NumPy: {time_np:.6f}s")
            print(f"  Manual: {time_manual:.6f}s")
            print(f"  Speedup: {time_manual/time_np:.2f}x")
            
            # Verify results
            correct = np.allclose(result_np, result_manual)
            print(f"  Results match: {correct}")

def run_all_exercises():
    """Run all exercises."""
    print("🚀 Cython Extensions - Student Exercises")
    print("=" * 60)
    
    print("\n📝 Exercise 1: Simple Math Operations")
    Exercise1.benchmark_simple_math()
    
    print("\n📝 Exercise 2: Matrix Operations")
    Exercise2.benchmark_matrix_ops()
    
    print("\n📝 Exercise 3: Performance Analysis")
    Exercise3.benchmark_matrix_sizes()
    
    print("\n📝 Exercise 4: Error Handling")
    # Test error handling
    try:
        A = np.random.rand(3, 3)
        B = np.random.rand(4, 4)
        Exercise4.safe_matrix_operation(A, B, lambda x, y: x + y)
    except Exception as e:
        print(f"Error handling test: {e}")
    
    print("\n📝 Exercise 5: Advanced Features")
    Exercise5.benchmark_multiplication()
    
    print("\n✅ All exercises completed!")
    print("\nNext steps:")
    print("1. Implement the C and Cython versions of these functions")
    print("2. Compare performance with the Python versions")
    print("3. Add more advanced features like parallel processing")
    print("4. Create your own Cython extensions")

if __name__ == "__main__":
    run_all_exercises()
