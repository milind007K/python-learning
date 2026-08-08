import os

print(dir(os))       #shows everything available inside the os module


#1.  Get current working directory
print(os.getcwd())

#2. change working directory
os.chdir('/Users/Lenovo/PycharmProjects/')
print(os.getcwd())

#3. List files and folders in a directory
print(os.listdir())

#4. If you want to make directory
os.makedirs('sample-1')
print(os.listdir())

#5. if you want to delete dir
# os.removedirs('sample-1')
# print(os.listdir())

#5.Create a new folder
os.mkdir("new_folder")

#6. Delete a folder
os.rmdir("new_folder")

#7. Check operating system name
print(os.name)