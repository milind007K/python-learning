#Property Decorators in Python (Getters, Setters, Deleters)
#Property decorators allow you to control how attributes of a class are accessed, modified, or deleted.

#1.Getter (@property) : Used to access a value like an attribute instead of calling a method.
class person:
    def __init__(self,name):
        self.name1 = name

    @property
    def name(self):
        return self.name1
#Here name() is accessed like a variable, not a function.
p = person("Milind")
print(p.name)

#2.Setter (@name.setter) : Used to modify the value of a property.
class person:
    def __init__(self,name):
        self._name = name

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self,value):
        self._name = value
p = person("Rahul")
p.name = "Aman"
print(p.name)

#3.Deleter (@name.deleter) : Used to delete a property value.
class Person:
    def __init__(self, name):
        self._name = name

    @property
    def name(self):
        return self._name

    @name.deleter
    def name(self):
        del self._name

p = Person("Rahul")
del p.name


#4.Why Property Decorators Are Used

# They help to:
#             1.)Control attribute access
#             2.)Add validation
#             3.)Protect data from direct modification