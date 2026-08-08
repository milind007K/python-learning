import re #The re module in Python is used to work with Regular Expressions (Regex).helps to search, match, and manipulate text patterns in strings.

#1. re.search() : Searches the first occurrence of a pattern in a string.
text = "My phone number is 9876543210"
match = re.search(r'\d+', text)          #\d+ means one or more digits.
print(match.group())

#2.re.findall() : Returns all matches of the pattern.
text = "Numbers: 10 20 30 40"
numbers = re.findall(r'\d+', text)
print(numbers)

#3.re.match() : Checks if the pattern matches at the beginning of the string.
text = "Hello World"
result = re.match(r'Hello', text)
print(result.group())

#4. Email Matching Example
text = "Contact me at milind123@gmail.com"
email = re.findall(r'\S+@\S+', text)
print(email)

#5.
