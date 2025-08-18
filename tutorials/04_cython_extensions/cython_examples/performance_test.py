#!/usr/bin/env python3
"""
Performance comparison between Cython and Python implementations.
This demonstrates the real differences in speed and memory usage.
"""

import time
import numpy as np
from simple_math import (
    add_integers_cython, add_integers_python,
    sum_array_cython, sum_array_python,
    create_int_array_cython, create_int_array_python
)

def benchmark_integer_addition():
    """Benchmark simple integer addition."""
    print("🔢 Benchmarking Integer Addition")
    print("=" * 40)
    
    a, b = 12345, 67890
    iterations = 1000000
    
    # Test Cython
    start = time.time()
    for _ in range(iterations):
        result = add_integers_cython(a, b)
    cython_time = time.time() - start
    
    # Test Python
    start = time.time()
    for _ in range(iterations):
        result = add_integers_python(a, b)
    python_time = time.time() - start
    
    print(f"Cython time: {cython_time:.6f} seconds")
    print(f"Python time: {python_time:.6f} seconds")
    print(f"Speedup: {python_time/cython_time:.2f}x")
    print()

def benchmark_array_sum():
    """Benchmark array summation."""
    print("📊 Benchmarking Array Summation")
    print("=" * 40)
    
    # Create large array - use smaller values to avoid overflow
    size = 1000000
    # Use values from 0 to 999 to avoid overflow when summing
    arr = np.array([i % 1000 for i in range(size)], dtype=np.int32)
    
    # Test Cython
    start = time.time()
    result_cython = sum_array_cython(arr)
    cython_time = time.time() - start
    
    # Test Python
    start = time.time()
    result_python = sum_array_python(arr)
    python_time = time.time() - start
    
    print(f"Array size: {size:,}")
    print(f"Cython time: {cython_time:.6f} seconds")
    print(f"Python time: {python_time:.6f} seconds")
    print(f"Speedup: {python_time/cython_time:.2f}x")
    print(f"Results match: {result_cython == result_python}")
    print()

def benchmark_array_creation():
    """Benchmark array creation with memory management."""
    print("🏗️  Benchmarking Array Creation")
    print("=" * 40)
    
    size = 100000
    
    # Test Cython (C memory management)
    start = time.time()
    result_cython = create_int_array_cython(size)
    cython_time = time.time() - start
    
    # Test Python (Python list comprehension)
    start = time.time()
    result_python = create_int_array_python(size)
    python_time = time.time() - start
    
    print(f"Array size: {size:,}")
    print(f"Cython time: {cython_time:.6f} seconds")
    print(f"Python time: {python_time:.6f} seconds")
    print(f"Speedup: {python_time/cython_time:.2f}x")
    print(f"Results match: {result_cython == result_python}")
    print()

def explain_differences():
    """Explain the key differences between Cython and Python."""
    print("🔍 Key Differences Explained")
    print("=" * 40)
    
    print("1. TYPE ANNOTATIONS:")
    print("   Cython: int a, int b → Static types, compiled to C")
    print("   Python: a, b → Dynamic types, interpreted")
    print()
    
    print("2. COMPILATION:")
    print("   Cython: .pyx → .c → .so (machine code)")
    print("   Python: .py → bytecode (interpreted)")
    print()
    
    print("3. MEMORY ACCESS:")
    print("   Cython: Direct C-level access, no object overhead")
    print("   Python: Python objects, reference counting, GIL")
    print()
    
    print("4. PERFORMANCE:")
    print("   Cython: 5-100x faster for numeric operations")
    print("   Python: Slower but more flexible")
    print()

if __name__ == "__main__":
    print("🚀 Cython vs Python Performance Comparison")
    print("=" * 50)
    print()
    
    explain_differences()
    benchmark_integer_addition()
    benchmark_array_sum()
    benchmark_array_creation()
    
    print("✅ Performance test completed!")
    print("\n💡 Key Takeaway: Cython provides significant speedups")
    print("   for numeric operations while maintaining Python-like syntax.")
