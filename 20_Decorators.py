#A decorator is used to modify or extend the behavior of a function without changing its actual code.
#It is written using the @ symbol.
#So decorators add extra functionality to an existing function.

#1.Basic Idea : A decorator wraps another function.
def decorator_function(original_function):
    def wrapper_function():
        print("Extra work before function runs")
        original_function()
    return wrapper_function


#2. Without Example @
def display():
    print("Hello World")

def decorator_function(original_function):
    def wrapper_function():
        print("Before function")
        original_function()
    return wrapper_function

decorated = decorator_function(display)
decorated()

#3.Using @ Decorator
def decorator_function(original_function):
    def wrapper_function():
        print("Before function")
        original_function()
    return wrapper_function

@decorator_function
def display():
    print("Hello World")

display()



#A decorator in Python is a function that adds extra functionality to another function without modifying its original code, using the @decorator_name syntax.