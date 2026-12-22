class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, other):
        if not isinstance(other, Point):
            return NotImplemented
        return self.x == other.x and self.y == other.y

    def __str__(self):
        return f"({self.x}, {self.y})"

p1 = Point(2, 3)
p2 = Point(2, 3)
p3 = Point(4, 5)

print(p1)          # (2, 3)
print(p1 == p2)    # True
print(p1 == p3)    # False