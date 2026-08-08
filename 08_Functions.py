#A function is a block of code that performs a specific task and can be reused many times.

def greet():
    print("Good Morning")
greet()



#1.A function can have default values.
def greet(name="Student"):
    print("Hello", name)

greet()
greet("Aman")