import math

class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

c1 = Circle(4)
print("Area of Circle:", c1.area())