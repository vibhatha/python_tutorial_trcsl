# Cython Extensions Setup Guide

## Quick Start

### 1. Install Dependencies
```bash
pip install cython numpy setuptools
```

### 2. Compile Extensions
```bash
cd tutorials/04_cython_extensions/cython_examples
python setup.py build_ext --inplace
```

### 3. Test Installation
```bash
cd ..
python 01_cython_basics.py
```

## What You Should See

✅ **Successful compilation** - No errors during build
✅ **Working examples** - Both simple math and matrix operations work
✅ **Performance comparison** - See speedups between Python and Cython

## Troubleshooting

### Common Issues

**❌ "No module named 'setuptools'"**
```bash
pip install setuptools
```

**❌ "gcc not found" (macOS)**
```bash
xcode-select --install
```

**❌ "gcc not found" (Windows)**
Install Visual Studio Build Tools or MinGW

**❌ "ImportError: dlopen"**
- Make sure you compiled the extensions first
- Check that you're in the right directory

### File Structure After Setup

```
cython_examples/
├── __init__.py
├── setup.py
├── simple_math.pyx
├── matrix_ops.pyx
├── simple_math.cpython-312-darwin.so  # Compiled extension
└── matrix_ops.cpython-312-darwin.so   # Compiled extension
```

## Next Steps

1. **Read the concepts**: `README.md`
2. **Run demonstrations**: `01_cython_basics.py`
3. **Detailed tutorial**: `02_practical_examples.py`
4. **Practice exercises**: `exercises.py`

## Learning Path

1. **Start here** → Read `README.md` for concepts
2. **See it work** → Run `01_cython_basics.py`
3. **Learn details** → Study `02_practical_examples.py`
4. **Practice** → Complete `exercises.py`
5. **Build your own** → Create new Cython extensions

## Success Criteria

You know everything is working when:
- ✅ Extensions compile without errors
- ✅ `01_cython_basics.py` runs successfully
- ✅ You see performance comparisons
- ✅ Both examples work correctly

## Need Help?

- Check the troubleshooting section above
- Read the detailed `README.md`
- Look at the error messages carefully
- Make sure all dependencies are installed
