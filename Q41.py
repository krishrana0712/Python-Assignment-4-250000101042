# Assignment 4, Question 41: Write a Python program to create a user-defined module containing a function to calculate the square of a number and import it into another program.

with open("sq_mod.py", "w") as f:
    f.write("def sq(n): return n*n\n")
import sq_mod
print(sq_mod.sq(6))
