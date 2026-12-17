# Decorators let you add extra behavior to a function, without changing the function's code.

# A decorator is a function that takes another function as input and returns a new function.


# def changecase(func):
#     def inner():
#        return func().upper()
#     return inner

# @changecase
# def myfunc():
#     return "Hello Shree"

# f1 = myfunc() # changecase(myfunc) -> returns inner()
# print(f1) # executes inner()

# @changecase
# def otherfunction():
#   return "I am speed!"

# f2 = otherfunction
# print(f2)

# print(changecase(myfunc())) 
# This gives error because it first calls  myfunc() which return "Hello ..." 
# and then changecase function tries to call "Hello ..."().upper() which is not callable

def my_decorator(func):

    def wrapper():
        print("Starting function...")

        func()

        print("Function completed.")

    return wrapper


def greet():
    print("Hello! Welcome.")

f1 = my_decorator(greet) # returns wrapper() with greet() inside

print(f1()) # executes wrapper() with greet() inside

# The above is actual format of any python decorator

# run different iterations of this 
# change return "Hello! Welcome." to print("Hello! ..")
# change return func() to func()
# change return func() to print(func())

# This is the best way to understand how nested functions work in Python