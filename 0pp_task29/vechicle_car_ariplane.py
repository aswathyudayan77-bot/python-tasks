class Vehicle:
    def move(self):
        print("Vehicle moves")

class Car(Vehicle):
    def move(self):
        print("Car moves on road")

class Airplane(Vehicle):
    def move(self):
        print("Airplane flies")

Car().move()
Airplane().move()