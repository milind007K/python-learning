#1.Duck Typing

class Duck:
    def sound(self):
        print("Quack")

class Dog:
    def sound(self):
        print("Bark")

def make_sound(animal):
    animal.sound()

d = Duck()
g = Dog()

make_sound(d)
make_sound(g)


#2.EAFP (Easier to Ask Forgiveness than Permission)
try:
    num = int(input("Enter a number: "))
    print(10 / num)
except:
    print("Something went wrong")

#3. Opposite Style (LBYL)  : means Look Before You Leap, where you check conditions before performing an action.\
num = input("Enter number")

if num.isdigit():
    num = int(num)