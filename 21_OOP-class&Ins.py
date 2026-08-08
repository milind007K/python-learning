#Classes and Instances
#1.A class is a blueprint or template used to create objects
class Person:
    pass

#2.An instance is an object created from a class.
class Person:
    pass

p1 = Person()
p2 = Person()

#3.Class with Attributes and Methods
class student:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def show(self):
        print(self.name , self.age)

s1  = student("rahul" , 21)
s2  = student("amey" , 23)

s1.show()
s2.show()