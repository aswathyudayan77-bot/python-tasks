class Animal:
    def eat(self):
        print("Animal eats")

class Lion(Animal):
    def eat(self):
        print("Lion eats meat")

class Cow(Animal):
    def eat(self):
        print("Cow eats grass")

Lion().eat()
Cow().eat()