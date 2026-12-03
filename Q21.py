# Assignment 4, Question 21: Write a function to calculate the sum of digits of a number.

def sum_digits(n):
    return sum(int(d) for d in str(abs(n)))
print(sum_digits(1234))
