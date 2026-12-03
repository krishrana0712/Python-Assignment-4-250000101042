# Assignment 4, Question 42: Write a program to create a module containing functions for addition, subtraction, multiplication and division.

with open("arith_mod.py", "w") as f:
    f.write("def add(a,b): return a+b\ndef sub(a,b): return a-b\ndef mul(a,b): return a*b\ndef div(a,b): return a/b\n")
import arith_mod
print(arith_mod.add(10, 2), arith_mod.sub(10, 2), arith_mod.mul(10, 2), arith_mod.div(10, 2))
