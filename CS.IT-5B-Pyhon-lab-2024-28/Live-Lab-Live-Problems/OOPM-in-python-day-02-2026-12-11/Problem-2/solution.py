# LiveCode Classroom - Solution
# Batch: CS.IT 5B Pyhon lab 2024-28
# Category: Live Lab Problems
# Question: Problem 2 (Rectangle Area (Calculations in Methods))
# Score: 1/1 (6/6 Test Cases Passed)
# Synced: Friday, December 11, 2026 at 11:31 AM

# Write your Python solution below
class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def calculate_area(self):
        return self.length * self.width

    def calculate_perimeter(self):
        return 2 * (self.length + self.width)

rect = Rectangle(10, 5)

print("Area:", rect.calculate_area())
print("Perimeter:", rect.calculate_perimeter())