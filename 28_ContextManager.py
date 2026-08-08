# A context manager is used to manage resources automatically, such as:
            # 1.files
            # 2.database connections
            # 3.network connections
# It ensures that resources are properly opened and closed, even if an error occurs.
# Context managers are used with the with statement.


#1. Basic Example (File Handling)
#instead of using
file = open("data.txt", "r")
content = file.read()
file.close()
#We use a context manager:
with open("data.txt", "r") as file:                      #why this is better?
    content = file.read()                                #because file get automatically closed
    print(content)




#@contextmanager is a decorator from the contextlib module used to create context managers easily using a generator function.
        #Instead of writing __enter__() and __exit__() methods, you can use yield.

#1️. import contextmanager
from contextlib import contextmanager

@contextmanager
def open_file(name, mode):
    f = open(name, mode)                                        # Explanation:
    yield f                                                         #1.File opens
    f.close()                                                       #2.yield gives the file to the with block
                                                                    #3.yield gives the file to the with block
with open_file("test.txt", "w") as f:
    f.write("Hello Python")


#2. Example with Messages
from contextlib import contextmanager

@contextmanager
def my_context():
    print("Start")
    yield
    print("End")

with my_context():
    print("Inside block")