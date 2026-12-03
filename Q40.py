# Assignment 4, Question 40: Write a program to demonstrate how local variables behave when two different functions use variables with the same name.

def f1():
    x = 1
    print("f1:", x)
def f2():
    x = 2
    print("f2:", x)
f1(); f2()
