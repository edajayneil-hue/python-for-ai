"""class Dog:
    def __init__(self, name):
        self.name = name

    def bark(self):
        print("Bark1!!")





jerry = Dog(name = "jerry")

print(jerry.name)

jerry.bark()
"""
class Animal:
    def __init__(self, name):
        self.name = name
    
    def eat(self):
        return f"{self.name} is eating."
    
    def sleep(self):
        return f"{self.name} is sleeping."
    

class Dog(Animal):
    def bark(self):
        return f"{self.name} says woof"


my_dog = Dog("Buddy")
my_dog2 = Dog(name = "Max")

print(my_dog.eat())
print(my_dog.sleep())

print(my_dog.bark())
