#list : A list is a data structure used to store multiple values in one variable.
#Lists are:Ordered , Changeable (mutable) ,  Allow duplicate values

courses = ['maths' , 'history' , 'hindi' , 'science' , 'computerSci']
courses2 = ['TOC' , 'OS' , 'DBMS']

print(courses[3])
print(courses[-2])  #Same result

#slicing
print(courses[0:3])
print(courses[:3])  #same result

#add an item to a list
courses.append('biology')
print(courses)

#if you want to change the location you can use
courses.insert(0 , 'biology')
print(courses)

#if you want to add two list
courses.extend(courses2)
print(courses)

#if you use append instead of extent it will only add whole list with bracket   Ex:[a,b,c,d,[x,y,z]] like this
courses.append(courses2)
print(courses)

#reverseing the list
courses.reverse()
print(courses)

#sorting
nums = [1,5,4,2,3]
nums.sort()
print(nums)

#enumerate() is used to get both the index (position) and the value of items in a loop.
            #Normally in a loop we only get the value, but enumerate() gives index + value.
for nums,courses in enumerate(courses , start=1):
    print(nums , courses)

    #Tuple (same as list only (immutable))

#1.Creating a Tuple
numbers = (10, 20, 30, 40)
print(numbers)

#2.Accessing Tuple Elements
numbers = (10, 20, 30, 40)

print(numbers[0])
print(numbers[2])

#3.Tuple Cannot Be Modified
numbers = (10, 20, 30)
#numbers[1] = 50
#print(numbers)  #will give error

#4.Tuple with Different Data Types
data = (10, "Milind", 3.5, True)
print(data)

#5.Length of Tuple
numbers = (10, 20, 30, 40)
print(len(numbers))

#6.Single Element Tuple (You must add a comma : Without comma Python treats it as integer)
t = (5,)
print(t)



#Sets (Unordered , Unique elements only , Mutable (can add/remove items))
#1.Creating a Set
numbers = {10, 20, 30, 40}
print(numbers)

#2.Sets Do Not Allow Duplicate Values  (Duplicate values are automatically removed.)
nums = {10, 20, 20, 30}
print(nums)

#3.Adding Elements to a Set
nums = {1, 2, 3}
nums.add(4)
print(nums)

#4.Removing Elements
nums.remove(2)

#5.Set Operations

#Union
A = {1, 2, 3}
B = {3, 4, 5}
print(A | B)

#Intersection
print(A & B)

#Difference
print(A - B)