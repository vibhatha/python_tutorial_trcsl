"""
Practical Cython Examples Tutorial

This tutorial provides two focused examples:
1. Simple integer addition using C and Cython
2. Matrix addition using C, Cython, and Python

Each example demonstrates different aspects of Cython integration.
"""

import time
import numpy as np

# Try to import compiled extensions
try:
    from cython_examples import simple_math, matrix_ops
    CYTHON_AVAILABLE = True
    print("✅ Cython extensions loaded successfully!")
except ImportError:
    CYTHON_AVAILABLE = False
    print("⚠️  Cython extensions not available. Please compile first:")
    print("   cd cython_examples && python setup.py build_ext --inplace")

def demonstrate_example_1():
    """Demonstrate Example 1: Simple Integer Addition"""
    print("\n" + "="*60)
    print("EXAMPLE 1: Simple Integer Addition")
    print("="*60)
    
    if not CYTHON_AVAILABLE:
        print("Skipping example - Cython extensions not available")
        return
    
    # Test data
    a, b = 42, 58
    
    print(f"\n📊 Adding integers: {a} + {b}")
    print("-" * 40)
    
    # Python implementation
    start = time.time()
    result_py = a + b
    time_py = time.time() - start
    
    # Cython implementation (calls C function)
    start = time.time()
    result_cy = simple_math.add_integers_cython(a, b)
    time_cy = time.time() - start
    
    print(f"Python result: {result_py} ({time_py:.8f}s)")
    print(f"Cython result: {result_cy} ({time_cy:.8f}s)")
    print(f"Results match: {result_py == result_cy}")
    
    # Test memory management
    print(f"\n🧠 Testing C memory management:")
    try:
        arr = simple_math.create_int_array_cython(10)
        print(f"Created array: {arr}")
    except Exception as e:
        print(f"Error: {e}")

def demonstrate_example_2():
    """Demonstrate Example 2: Matrix Addition"""
    print("\n" + "="*60)
    print("EXAMPLE 2: Matrix Addition")
    print("="*60)
    
    if not CYTHON_AVAILABLE:
        print("Skipping example - Cython extensions not available")
        return
    
    # Create test matrices
    rows, cols = 100, 100
    A, B = matrix_ops.create_test_matrices(rows, cols)
    
    print(f"\n📊 Matrix addition: {rows}x{cols} matrices")
    print("-" * 40)
    
    # Python/NumPy implementation
    start = time.time()
    result_py = matrix_ops.matrix_add_python(A, B)
    time_py = time.time() - start
    
    # Cython implementation (calls C function)
    start = time.time()
    result_cy = matrix_ops.matrix_add_cython(A, B)
    time_cy = time.time() - start
    
    # Cython manual implementation
    start = time.time()
    result_cy_manual = matrix_ops.matrix_add_cython_manual(A, B)
    time_cy_manual = time.time() - start
    
    print(f"Python/NumPy: {time_py:.6f}s")
    print(f"Cython (C):   {time_cy:.6f}s")
    print(f"Cython (manual): {time_cy_manual:.6f}s")
    
    # Verify results
    correct_py = matrix_ops.verify_matrix_addition(A, B, result_py)
    correct_cy = matrix_ops.verify_matrix_addition(A, B, result_cy)
    correct_cy_manual = matrix_ops.verify_matrix_addition(A, B, result_cy_manual)
    
    print(f"\n✅ Results verification:")
    print(f"Python/NumPy: {correct_py}")
    print(f"Cython (C):   {correct_cy}")
    print(f"Cython (manual): {correct_cy_manual}")
    
    # Performance comparison
    if time_py > 0:
        speedup_cy = time_py / time_cy
        speedup_cy_manual = time_py / time_cy_manual
        print(f"\n🚀 Performance comparison:")
        print(f"Cython (C) speedup: {speedup_cy:.2f}x")
        print(f"Cython (manual) speedup: {speedup_cy_manual:.2f}x")

def explain_cython_concepts():
    """Explain key Cython concepts used in the examples"""
    print("\n" + "="*60)
    print("KEY CYTHON CONCEPTS")
    print("="*60)
    
    print("\n🔧 1. Type Declarations:")
    print("   cdef int a, b          # C integer types")
    print("   cdef double* arr       # C pointer types")
    print("   cdef np.ndarray[DTYPE_t, ndim=2] matrix  # NumPy array types")
    
    print("\n🔧 2. C Function Declarations:")
    print("   cdef extern from 'header.h':")
    print("       int function_c(int a, int b)")
    
    print("\n🔧 3. Memory Management:")
    print("   cdef int* arr = <int*>malloc(size * sizeof(int))")
    print("   try:")
    print("       # Use memory")
    print("   finally:")
    print("       free(arr)  # Always free!")
    
    print("\n🔧 4. NumPy Integration:")
    print("   cdef np.ndarray[DTYPE_t, ndim=2] result")
    print("   result = np.zeros((rows, cols), dtype=np.float64)")
    print("   &result[0, 0]  # Get pointer to data")

def provide_student_exercises():
    """Provide exercises for students"""
    print("\n" + "="*60)
    print("STUDENT EXERCISES")
    print("="*60)
    
    print("\n🎯 Exercise 1: Extend the Simple Math Module")
    print("   - Add a function to multiply two integers")
    print("   - Add a function to calculate factorial")
    print("   - Add a function to find the maximum of an array")
    print("   - Implement these in both C and Cython")
    
    print("\n🎯 Exercise 2: Extend the Matrix Operations Module")
    print("   - Add matrix subtraction (A - B)")
    print("   - Add scalar multiplication (c * A)")
    print("   - Add matrix transpose")
    print("   - Implement these in C, Cython, and Python")
    
    print("\n🎯 Exercise 3: Performance Analysis")
    print("   - Benchmark different matrix sizes")
    print("   - Compare Python, Cython, and NumPy performance")
    print("   - Create performance graphs")
    
    print("\n🎯 Exercise 4: Error Handling")
    print("   - Add proper error checking for matrix dimensions")
    print("   - Handle memory allocation failures")
    print("   - Add input validation")
    
    print("\n🎯 Exercise 5: Advanced Features")
    print("   - Implement matrix multiplication")
    print("   - Add support for different data types")
    print("   - Use OpenMP for parallel processing")

def compilation_instructions():
    """Provide compilation instructions"""
    print("\n" + "="*60)
    print("COMPILATION INSTRUCTIONS")
    print("="*60)
    
    print("\n📋 Step 1: Install Dependencies")
    print("   pip install cython numpy setuptools")
    
    print("\n📋 Step 2: Navigate to cython_examples directory")
    print("   cd tutorials/04_cython_extensions/cython_examples")
    
    print("\n📋 Step 3: Compile the extensions")
    print("   python setup.py build_ext --inplace")
    
    print("\n📋 Step 4: Test the compilation")
    print("   python -c 'from simple_math import add_integers_cython; print(add_integers_cython(5, 3))'")
    
    print("\n📋 Step 5: Run the tutorial")
    print("   cd .. && python 02_practical_examples.py")

def troubleshooting_tips():
    """Provide troubleshooting tips"""
    print("\n" + "="*60)
    print("TROUBLESHOOTING TIPS")
    print("="*60)
    
    print("\n🔧 Common Issues:")
    print("   - 'gcc not found': Install a C compiler")
    print("   - 'numpy not found': Install numpy before cython")
    print("   - 'ImportError': Make sure to compile first")
    print("   - 'MemoryError': Check memory allocation in C code")
    
    print("\n🔧 Debugging:")
    print("   - Use cython --annotate file.pyx to see generated C code")
    print("   - Add print statements in Cython code")
    print("   - Use gdb for debugging C code")
    print("   - Check compiler warnings")

if __name__ == "__main__":
    print("🚀 Practical Cython Examples Tutorial")
    print("=" * 60)
    
    demonstrate_example_1()
    demonstrate_example_2()
    explain_cython_concepts()
    provide_student_exercises()
    compilation_instructions()
    troubleshooting_tips()
    
    print("\n✅ Tutorial completed!")
    print("\nNext steps:")
    print("1. Compile the Cython extensions")
    print("2. Run the examples")
    print("3. Complete the student exercises")
    print("4. Experiment with your own Cython code")
