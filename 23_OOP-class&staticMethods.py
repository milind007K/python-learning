#In Python classes, there are three types of methods:

#1. A class method works with the class itself, not the individual object.
                            #It uses the decorator:
                            #@classmethod    (and takes cls as the first parameter (instead of self).)

class Student:
    school = "ABC School"

    @classmethod
    def change_school(cls, name):
        cls.school = name

Student.change_school("XYZ School")

print(Student.school)


#2. Static Method

#A static method is just a normal function inside a class.
            #It does not use self or cls

class Math():

    @staticmethod
    def add(a,b):
        return a+b
print(Math.add(6,7))


#3.using both class method and static method
class Example:

    x = 10

    @classmethod
    def show_class(cls):
        print(cls.x)

    @staticmethod
    def show_static():
        print("This is static method")

Example.show_class()
Example.show_static()


#4. diffrence

# Feature	            |    Class Method	     |    Static Method
#--------------------------------------------------------------------------
# Decorator	            |   @classmethod	     |    @staticmethod
# First Parameter	    |    cls	             |        None
# Works With	        |   Class variables	     |    Independent functions
# Access Class Data	    |       Yes	             |         No