class Bird:
    def fly(self):
        print("Bird flies")

class Sparrow(Bird):
    def fly(self):
        print("Sparrow flies high")

class Ostrich(Bird):
    def fly(self):
        print("Ostrich cannot fly")

Sparrow().fly()
Ostrich().fly()