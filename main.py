import math

class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def set_width(self, width):
        self.width = width
    
    def set_height(self, height):
        self.height = height
    
    def get_area(self):
        area =  self.width * self.height
        return area
    
    def get_perimeter(self):
        perimeter = 2 * (self.width + self.height)
        return perimeter

    def get_diagonal(self):
        diagonal = math.sqrt(self.width**2 + self.height**2)
        return diagonal

    def get_picture(self):
        if (self.height > 50) or (self.width > 50):
            return f"Too big for picture."
        height_lines = self.height
        width_lines = self.width
        picture = ''
        line = '*' * width_lines
        for i in range(height_lines):
            picture += f"{line}\n"
        return picture
    
    def get_amount_inside(self, shape):
        if shape.height == 0 or shape.width == 0:
            return 0
        horizontal = self.width // shape.width
        vertical   = self.height // shape.height
        return horizontal * vertical

    def __str__(self):
        return f"Rectangle(width={self.width}, height={self.height})"

class Square(Rectangle):
    def __init__(self, side_length):
        super().__init__(width=side_length, height=side_length)
        self.side_length = side_length

    def set_width(self, width):
        self.width = width
        self.height = width
        self.side_length = width

    def set_height(self, height):
        self.height = height
        self.width = height
        self.side_length = height

    def set_side(self, side_length):
        self.width = side_length
        self.height = side_length
        self.side_length = side_length

    def __str__(self):
        return f"Square(side={self.side_length})"