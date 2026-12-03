# Assignment 4, Question 49: Write a program to create a user-defined module for student marks calculation and use it in another Python program.

with open("stud_mod.py", "w") as f:
    f.write("def total(m): return sum(m)\n")
import stud_mod
print("Total:", stud_mod.total([80, 90, 85]))
