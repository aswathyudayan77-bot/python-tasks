import math

class Rectangle:
    def __init__(self, l, w):
        self.l = l
        self.w = w

    def area(self):
        print("Rectangle area:", self.l * self.w)

class Circle:
    def __init__(self, r):
        self.r = r

    def area(self):
        print("Circle area:", math.pi * self.r * self.r)

Rectangle(4, 5).area()
Circle(3).area()