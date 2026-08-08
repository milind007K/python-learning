f = open('text1.txt' , 'r')
print(f.mode)    #tell the model of the file whether it is a read , write , append etc

print(f.name)    #tells the name of the file
f.close()


with open('text1.txt','r') as f:
    f_content = f.read()
    print(f_content)


# Writing to a File  (This will create or overwrite the file.)
file = open("data.txt", "w")
file.write("Hello Python")
file.close()

#Appending to a File
file = open("data.txt", "a")
file.write("\nWelcome to file handling")
file.close()