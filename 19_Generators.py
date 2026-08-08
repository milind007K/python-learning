#A generator is a special type of function that returns values one at a time instead of returning all values at once.
def count_up(n):
    i = 1
    while i <= n:
        yield i
        i += 1

for num in count_up(5):
    print(num)


#Difference Between return and yield
#    return	                  yield
# 1.Ends the function	   1.Pauses the function
# 2.Returns one value	   2.Can return many values one by one
# 3.Uses more memory	   3.Uses less memory
def numbers():
    return [1,2,3,4,5]

def numbers():
    for i in range(1,6):
        yield i

#Generator Object : When a generator function is called, it does not run immediately.
g = count_up(3)
print(g)

#Using next() with Generator
g = count_up(3)

print(next(g))
print(next(g))
print(next(g))


#Generator Expression
squares = (x*x for x in range(5))

for num in squares:
    print(num)