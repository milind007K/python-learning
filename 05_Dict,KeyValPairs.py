#A dictionary in Python is used to store data in key–value pairs
#   Key = word
#   Value = meaning of the word

#1.Creating a Dictionary
student = {
    "name": "Rahul",
    "age": 20,
    "course": "BCA"
}
print(student)


#2.Accessing Values
print(student["name"])

#3.Adding a New Item
student["city"] = "Mumbai"
print(student)

#4.Changing Values
student["age"] = 21
print(student)

#5.Removing Items
student.pop("age")
del student["course"]
