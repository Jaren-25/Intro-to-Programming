import math
"""
Title: Calculating Areas
Authors: Ethan Ferguson (Jester), Tim (resident autist), Camden (local vampire), Eli (usurper)
    Isaac (idk), Jaren (local guy)

Description: math2.py computes the areas of various shapes
"""


# Calculate the area of a square
square_length = float(input("What is the length of the square? "))
square_area = square_length ** 2
print(f"The area of the square is {square_area}")
print()


# Calculate the area of a rectangle

rec_length = float(input("What is the length of the rectangle? "))
rec_width = float(input("What is the width of the rectangle? "))
rec_area = rec_length * rec_width
print(f"The area of the rectangle is {rec_area}")
print()

# Calculate the area of circle
radius = float(input("What is the radius of the circle? "))
circle_area = math.pi * (radius ** 2)
print(f"The area of the circle is {circle_area}")
print()

# stretch goals
# number 1 is done
 