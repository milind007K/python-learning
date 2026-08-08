# Special Methods (Magic / Dunder Methods) in Python
#Special methods are predefined methods in Python that have double underscores (__) at the beginning and end of their names.

#Example: __init__ , __str__ , __add__ etc            They are called Dunder Methods (Double Under Methods).

#1 . __init__() Method (Constructor) : This method runs automatically when an object is created.
class student:
    def __init__(self,name):
        self.name = name

s = student("rahul")
print(s.name)


#2.__str__() Method : Controls how an object is printed.
class person():
    def __init__(self,name):
        self.name = name
    def __str__(self):
        return f"person name is {self.name}"

p = person("Aman")
print(p)


#3.__add__() Method : Defines how objects behave when using + operator.
class Number:
    def __init__(self, value):
        self.value = value

    def __add__(self, other):
        return self.value + other.value

n1 = Number(10)
n2 = Number(20)

print(n1 + n2)



#4.Why They Are Used
# -->  Special methods help Python integrate custom objects with built-in functions and operators.


#5.Common magic methods
# Method	           |             Purpose
#----------------------------------------------------------
# __init__	           |         Constructor
# __str__	           |         String representation
# __len__	           |         Length of object
# __add__	           |         Addition operator
# __sub__	           |         Subtraction operator
# __eq__	           |         Equality comparison