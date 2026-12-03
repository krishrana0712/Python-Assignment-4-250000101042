# Assignment 4, Question 32: Write a function to demonstrate variable-length arguments using *args.

def total(*args):
    return sum(args)
print(total(1, 2, 3, 4))
