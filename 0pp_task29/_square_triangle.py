class Shape:
    def draw(self):
        print("Drawing shape")

class Square(Shape):
    def draw(self):
        print("Drawing square")

class Triangle(Shape):
    def draw(self):
        print("Drawing triangle")

Square().draw()
Triangle().draw()