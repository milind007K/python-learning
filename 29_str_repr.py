# 1. str() is used to create a readable and user-friendly representation of an object.
# It calls the __str__() method of the object.

name = "Milind"                       #Used when:
                                                #1.Printing values
print(str(name))                                #2.Showing output to users


#2.repr() is used to create an official or developer representation of an object.
#It calls the __repr__() method.

name = "Milind"                            #Used when:
                                                     #1. debugging
print(repr(name))                                    #2. Debugging
                                                     #3. Developer inspection


#3. Example with Class
class Student:

    def __init__(self, name):
        self.name = name

    def __str__(self):
        return f"Student name is {self.name}"

    def __repr__(self):
        return f"Student('{self.name}')"

s = Student("Rahul")

print(str(s))
print(repr(s))


#4.Difference
# Feature	       |     str()	                |        repr()
# ----------------------------------------------------------------------
# Purpose	       |  User readable output	    |    Developer/debugging
# Method used	   |     __str__()	            |        __repr__()
# Output style     |  Simple and clean	        |    Detailed and exact