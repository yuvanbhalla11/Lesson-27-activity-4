import math

# Create Circle class
class Circle:
    def __init__(self, radius):
        self.radius = radius

    # Method to calculate area
    def area(self):
        return math.pi * self.radius ** 2

    # Method to calculate perimeter (circumference)
    def perimeter(self):
        return 2 * math.pi * self.radius


# Create object
c1 = Circle(7)

# Display results
print("Radius:", c1.radius)
print("Area:", c1.area())
print("Perimeter:", c1.perimeter())