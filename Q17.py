# Assignment 4, Question 17: Write a function to calculate the factorial of a number.

def fact(n):
    r = 1
    for i in range(1, n + 1): r *= i
    return r
print(fact(5))
