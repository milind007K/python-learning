message = "hello world "  #strings
message2 = 'jai shree ram'
message3 = 'hi my name is\' milind khorgade'   ##you can also use in single quote but if 1 more single quote comes use backslash


print(message)
print(message2)
print(message3)

print(len(message))  #this will print the lenght of the message

print(message[10])   #this will print sting at index 10th

print(message[0:5])  #this is print index from 0th index to 5th index


print(message2.upper())
print(message2.count('a'))
print(message.replace('world' , 'universe'))


a = "milind "
b = "khorgade"

print(a+b)

print(f"My name is {a} {b}")   #with the use of f string you can use print inside the brackets