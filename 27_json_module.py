#JSON (JavaScript Object Notation) is a lightweight format used to store and exchange data, especially in web APIs and web applications.
#Python provides the json module to convert data between Python objects and JSON format


#1.Import the JSON Module
import json


#2.Convert Python Object → JSON (json.dumps()) : dumps() converts a Python dictionary into a JSON string.
people_data = {
    "name": "Rahul",
    "age": 21,
    "city": "Nagpur"
}

data = json.dumps(people_data)
print(data)


#3.Convert JSON → Python Object (json.loads()) : loads() converts a JSON string into a Python dictionary.
import json

json_data = '{"name": "Rahul", "age": 21}'

data = json.loads(json_data)

print(data["name"])


#4.Writing JSON to a File (json.dump()) : dump() writes JSON data to a file.
import json

with open("states.json", "w") as file:
    json.dump(data, file)


#5.Reading JSON from a File (json.load()) : load() reads JSON data from a file.
import json

with open("states.json", "r") as file:
    data = json.load(file)

for state in data['states']:
    print(state)


#6.Summary of JSON Functions
#     Function	        |               Purpose
# -------------------------------------------------------------
# json.dumps()	        |        Python → JSON string
# json.loads()	        |        JSON string → Python
# json.dump()	        |        Write JSON to file
# json.load()	        |        Read JSON from file