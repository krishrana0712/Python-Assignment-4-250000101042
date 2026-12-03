# Assignment 4, Question 38: Write a program to demonstrate the difference between local and global variables having the same name.

x = "global"
def f():
    x = "local"
    print("Inside:", x)
f()
print("Outside:", x)
