# File: mymath_module.py
def add(a, b):
    return a + b

# Notebook cells
import mymath_module
print(mymath_module.add(7, 8))

from mymath_module import add
print(add(7, 8))
