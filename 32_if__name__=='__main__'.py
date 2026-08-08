#1. what is __name__ ?
#Every Python file has a special variable called __name__
#Its value depends on how the file is executed

# Situation	           |      Value of __name__
# ---------------------------------------------
# Run directly	       |        "__main__"
# Imported as module   |        File name

def hello():
    print("Hello World")

if __name__ == '__main__':
    hello()

#2.why it is used ?
# 1.To control code execution
# 2.To prevent certain code from running when imported
# 3.Commonly used for:
#                     1.Testing code
#                     2.Running main programs