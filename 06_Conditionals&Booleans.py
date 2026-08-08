language = 'python'

if language == 'python':
    print("py")
elif language == 'java':
    print("java")
elif language == 'C++':
    print("C++")

else:
    print("Invalid Statement")


n = int(input("Enter the Number : "))

if(n > 85):
    print("A grade : keep it up")
elif(n >= 70 and n <= 85):
    print("B grade")
elif(n >= 60 and n <= 69):
    print("C grade")
elif(n >= 50 and n <= 59):
    print("D grade")
else:
    print("you failed , Better Luck Next Time")