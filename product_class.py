class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def display(self):
        print("Product Name:", self.name)
        print("Price:", self.price)

p1 = Product("Laptop", 60000)
p1.display()