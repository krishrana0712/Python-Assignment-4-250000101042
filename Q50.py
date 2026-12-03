# Assignment 4, Question 50: Write a program to create a simple user-defined package containing two modules and import functions from both modules.

import os
os.makedirs("pkg", exist_ok=True)
open("pkg/__init__.py", "w").close()
open("pkg/m1.py", "w").write("def f1(): return 'Module 1'\n")
open("pkg/m2.py", "w").write("def f2(): return 'Module 2'\n")
from pkg.m1 import f1
from pkg.m2 import f2
print(f1(), f2())
