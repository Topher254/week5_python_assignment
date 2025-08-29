# Created by Sarota Raphael

class Dog:
    def move(self):
        print("Dog is running 🐕")

class Bird:
    def move(self):
        print("Bird is flying 🐦")

class Fish:
    def move(self):
        print("Fish is swimming 🐠")

# Polymorphism in action
animals = [Dog(), Bird(), Fish()]

for one_animal in animals:
    one_animal.move()
