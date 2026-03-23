class Person:
    def __init__(self, name, city):
        self.name = name
        self.city = city

    def display(self):
        print("Name:", self.name)
        print("City:", self.city)

p1 = Person("Rahul", "Delhi")
p1.display()