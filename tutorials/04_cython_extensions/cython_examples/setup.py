"""
Setup script for Cython extensions.

This script compiles the Cython .pyx files into C extensions.
"""

from setuptools import setup, Extension
from Cython.Build import cythonize
import numpy as np

# Define the extensions
extensions = [
    Extension(
        "simple_math",
        sources=["simple_math.pyx"],
        include_dirs=[np.get_include()],
        extra_compile_args=["-O3"],  # Optimization
    ),
    Extension(
        "matrix_ops", 
        sources=["matrix_ops.pyx"],
        include_dirs=[np.get_include()],
        extra_compile_args=["-O3"],  # Optimization
    ),
]

# Setup configuration
setup(
    name="cython_examples",
    version="0.1.0",
    description="Simple Cython examples for learning",
    author="Python Tutorial",
    ext_modules=cythonize(extensions, compiler_directives={
        'language_level': 3,
        'boundscheck': False,
        'wraparound': False,
        'initializedcheck': False,
    }),
    install_requires=[
        'numpy>=1.19.0',
        'cython>=0.29.0',
    ],
    zip_safe=False,
)
