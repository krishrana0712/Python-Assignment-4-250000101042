# Assignment 4, Question 25: Write a function to find the length of a string without using the len() function.

def str_len(s):
    c = 0
    for _ in s: c += 1
    return c
print(str_len("Python"))
