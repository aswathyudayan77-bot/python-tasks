class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def display(self):
        print("Car Brand:", self.brand)
        print("Car Model:", self.model)

c1 = Car("Toyota", "Corolla")
c1.display()