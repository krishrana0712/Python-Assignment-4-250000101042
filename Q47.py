# Assignment 4, Question 47: Write a program to use the random module to generate five random integers.

import random
print([random.randint(1, 50) for _ in range(5)])
