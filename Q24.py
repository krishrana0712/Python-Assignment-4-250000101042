# Assignment 4, Question 24: Write a function to count vowels in a given string.

def count_vowels(s):
    return sum(1 for c in s.lower() if c in "aeiou")
print(count_vowels("Education"))
