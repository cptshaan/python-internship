class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def __eq__(self, other):
        if not isinstance(other, Rectangle):
            return NotImplemented
        return self.area() == other.area()

rect1 = Rectangle(4, 6)   # area 24
rect2 = Rectangle(3, 8)   # area 24
rect3 = Rectangle(2, 10)  # area 20

print(rect1 == rect2)  # True (same area)
print(rect1 == rect3)  # False (different area)