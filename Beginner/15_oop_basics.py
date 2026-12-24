"""Topic 15: Object-oriented programming basics"""


class Dog:                              # a class is a blueprint
    def __init__(self, name, age):      # runs when an object is created
        self.name = name
        self.age = age

    def bark(self):                     # a method is a function in a class
        print(f"{self.name} says Woof!")


dog1 = Dog("Bruno", 3)                  # objects made from the class
dog2 = Dog("Luna", 5)
dog1.bark()
dog2.bark()
print(dog1.name, dog1.age)


class Puppy(Dog):                       # inheritance: Puppy reuses Dog
    def play(self):
        print(f"{self.name} is playing")


puppy = Puppy("Max", 1)
puppy.bark()
puppy.play()

# PRACTICE
# 1. Create a Car class with brand and speed.
# 2. Create a BankAccount class with deposit() and withdraw().
