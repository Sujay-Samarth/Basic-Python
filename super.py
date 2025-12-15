class Shape:
    def __init__(self, colour, is_filled):
        self.colour = colour
        self.is_filled = is_filled
        
    def describe(self):
        print(f"it is  {self.colour} and {'filled' if self.is_filled else 'not filled'}")

class Circle(Shape):
    def __init__(self, radius, colour, is_filled):
        super().__init__(colour, is_filled)
        self.radius = radius
        

    def describe(self): # OVERRIDING
        super().describe()
        print(f"it a circle wiht area of {3.14 * self.radius ** 2} " )


class Rectangle(Shape):
    def __init__(self, width, height, colour, is_filled):
        super().__init__(colour, is_filled)
        self.width = width
        self.height = height

    def describe(self):
            super().describe()
            print(f"it is a rectangle with area of {self.width * self.height}")
        
class Square(Shape):
    def __init__(self, side_length, colour, is_filled):
        super().__init__(colour, is_filled)
        self.side_length = side_length

    def describe(self):
            super().describe()
            print(f"it is a square with area of {self.side_length ** 2}")

circle = Circle(5, "red", True)
rectangle= Rectangle(4, 6, "blue", False)
square = Square(3, "green", True)


circle.describe()
rectangle.describe()
square.describe()
