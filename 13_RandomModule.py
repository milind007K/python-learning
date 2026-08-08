import random

#1.random() : Generates a random floating-point number between 0 and 1.
print(random.random())

#2.randint() : Generates a random integer between two numbers (inclusive)
print(random.randint(1,10))

#3.randrange() : Generates a random number within a range.
print(random.randrange(1, 20))

#4.choice() : Selects a random element from a list.
fruits = ["apple", "banana", "mango"]
print(random.choice(fruits))

#5.shuffle() : Randomly rearranges the elements of a list.
numbers = [1, 2, 3, 4, 5]
random.shuffle(numbers)
print(numbers)

#6.sample() : Selects multiple random elements from a list.
numbers = [1,2,3,4,5,6]
print(random.sample(numbers, 3))