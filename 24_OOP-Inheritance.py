#Inheritance is a concept where one class acquires the properties and methods of another class.

class animal:                                                         #Animal is the parent class
    def speak(self):
        print("Animal make sound")

class dog(animal):                                                    #Dog is the child class
    def bark(self):
        print("Dog Bark")

d = dog()                                                             #Dog can use the method speak() from Animal.

d.speak()
d.bark()


#ypes of Inheritance in Python

# 1.Single Inheritance : One child inherits from one parent.

# 2. Multiple Inheritance : One child inherits from multiple parents.

# 3. Multilevel Inheritance : A child inherits from another child class.

# 4. Hierarchical Inheritance : Multiple children inherit from one parent.

#5. Hybrid Inheritance : Combination of different inheritance types