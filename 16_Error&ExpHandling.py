try:
    num = int(input("Enter a number: "))
    print(10 / num)
except:
    print("An error occurred")

#Handling Specific Errors

try:
    num = int(input("Enter number: "))
    result = 10 / num
    print(result)

except ZeroDivisionError:
    print("Cannot divide by zero")

except ValueError:
    print("Invalid input")


