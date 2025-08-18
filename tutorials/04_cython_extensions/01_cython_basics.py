"""
Cython Basics - Example Demonstrations

This file demonstrates the actual working Cython examples in this module.
Run this after reading the README.md for concepts and compiling the extensions.
"""

import time
import numpy as np

def demonstrate_example_1():
    """Demonstrate Example 1: Simple Integer Addition"""
    print("🔧 Example 1: Simple Integer Addition")
    print("=" * 50)
    
    print("\n📋 What this example demonstrates:")
    print("• Basic C function integration with Cython")
    print("• Type declarations for performance")
    print("• Memory management with C")
    print("• Simple benchmarking")
    
    # Try to import the compiled extension
    try:
        from cython_examples import simple_math
        print("\n✅ Successfully imported compiled Cython extension!")
        
        # Test the functions
        a, b = 42, 58
        print(f"\n🧮 Testing integer addition: {a} + {b}")
        
        # Python version
        start = time.time()
        result_py = a + b
        time_py = time.time() - start
        
        # Cython version (calls C function)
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
            
    except ImportError:
        print("\n❌ Cython extension not available!")
        print("Please compile the extensions first:")
        print("cd cython_examples && python setup.py build_ext --inplace")

def demonstrate_example_2():
    """Demonstrate Example 2: Matrix Addition"""
    print("\n🔧 Example 2: Matrix Addition")
    print("=" * 50)
    
    print("\n📋 What this example demonstrates:")
    print("• NumPy integration with Cython")
    print("• Memory views for efficient array access")
    print("• Performance comparison between implementations")
    print("• Matrix operations with C functions")
    
    # Try to import the compiled extension
    try:
        from cython_examples import matrix_ops
        print("\n✅ Successfully imported compiled Cython extension!")
        
        # Create test matrices
        rows, cols = 100, 100
        A = matrix_ops.create_test_matrices(rows, cols)[0]
        B = matrix_ops.create_test_matrices(rows, cols)[1]
        
        print(f"\n🧮 Testing matrix addition: {rows}x{cols} matrices")
        
        # Python/NumPy version
        start = time.time()
        result_py = matrix_ops.matrix_add_python(A, B)
        time_py = time.time() - start
        
        # Cython version (calls C function)
        start = time.time()
        result_cy = matrix_ops.matrix_add_cython(A, B)
        time_cy = time.time() - start
        
        # Cython manual version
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
            
    except ImportError:
        print("\n❌ Cython extension not available!")
        print("Please compile the extensions first:")
        print("cd cython_examples && python setup.py build_ext --inplace")

def show_compilation_status():
    """Show the current compilation status and next steps."""
    print("\n🔧 Compilation Status Check")
    print("=" * 40)
    
    try:
        from cython_examples import simple_math, matrix_ops
        print("✅ Cython extensions are compiled and ready!")
        print("✅ You can run both examples successfully.")
        
    except ImportError:
        print("❌ Cython extensions are not compiled.")
        print("\n📋 To compile the extensions:")
        print("1. cd tutorials/04_cython_extensions/cython_examples")
        print("2. python setup.py build_ext --inplace")
        print("3. cd ..")
        print("4. python 01_cython_basics.py")
        
        print("\n📋 Prerequisites:")
        print("• Install Cython: pip install cython")
        print("• Install NumPy: pip install numpy")
        print("• Install a C compiler (gcc, clang, or MSVC)")

def demonstrate_file_structure():
    """Show the file structure and explain each component."""
    print("\n📁 File Structure Explanation")
    print("=" * 40)
    
    print("\n📋 Cython Examples Package (cython_examples/):")
    print("• simple_math.pyx    - Cython source for Example 1")
    print("• simple_math.h      - C header file")
    print("• simple_math.c      - C implementation")
    print("• matrix_ops.pyx     - Cython source for Example 2")
    print("• matrix_ops.h       - C header file")
    print("• matrix_ops.c       - C implementation")
    print("• setup.py           - Compilation script")
    print("• __init__.py        - Package initialization")
    
    print("\n📋 Tutorial Files:")
    print("• README.md          - Complete concepts and documentation")
    print("• 01_cython_basics.py - This file (demonstrations)")
    print("• 02_practical_examples.py - Detailed tutorial")
    print("• exercises.py       - Student exercises")

def show_next_steps():
    """Show what students should do next."""
    print("\n🎯 Next Steps")
    print("=" * 20)
    
    print("\n📋 If extensions are compiled:")
    print("1. ✅ Run this demonstration (you're here!)")
    print("2. 📖 Read 02_practical_examples.py for detailed tutorial")
    print("3. 🏋️  Complete exercises in exercises.py")
    print("4. 🔧 Create your own Cython extensions")
    
    print("\n📋 If extensions are NOT compiled:")
    print("1. 🔧 Compile the extensions first")
    print("2. ✅ Then run this demonstration")
    print("3. 📖 Continue with the steps above")

if __name__ == "__main__":
    print("🚀 Cython Examples Demonstration")
    print("=" * 60)
    print("This file demonstrates the actual working Cython examples.")
    print("Make sure you've read README.md for concepts first!")
    
    show_compilation_status()
    demonstrate_file_structure()
    demonstrate_example_1()
    demonstrate_example_2()
    show_next_steps()
    
    print("\n✅ Demonstration completed!")
    print("\n💡 Remember:")
    print("• README.md contains all the concepts and explanations")
    print("• This file shows the examples in action")
    print("• 02_practical_examples.py provides detailed tutorial")
    print("• exercises.py contains practice problems")
