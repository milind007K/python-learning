class Student:
    school = "ABC School"   # class variable

    def __init__(self, name):
        self.name = name    # instance variable

s1 = Student("Rahul")
s2 = Student("Aman")

print(s1.school)
print(s2.school)


#Changing Class Variable
Student.school = "XYZ School"

print(s1.school)
print(s2.school)


#