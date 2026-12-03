# Assignment 4, Question 34: Write a function that accepts a string and returns the number of uppercase and lowercase characters.

def case_count(s):
    return sum(c.isupper() for c in s), sum(c.islower() for c in s)
print(case_count("PyThOn"))
