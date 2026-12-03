# Assignment 4, Question 39: Write a program to modify a global variable inside a function using the global keyword.

count = 0
def inc():
    global count
    count += 1
inc()
print("Updated global:", count)
