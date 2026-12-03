# Assignment 4, Question 18: Write a function to check whether a number is prime.

def is_prime(n):
    return n > 1 and all(n % i != 0 for i in range(2, int(n**0.5)+1))
print(is_prime(17))
