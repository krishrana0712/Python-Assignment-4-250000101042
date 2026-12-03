# Assignment 4, Question 19: Write a function to check whether a string is a palindrome.

def is_pal(s):
    return s.lower() == s.lower()[::-1]
print(is_pal("Madam"))
