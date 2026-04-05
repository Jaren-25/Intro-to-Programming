import math

def compute_area_square(n):
    area_square = n *n
    return area_square

def compute_area_cirlce(r):
    circle_area = math.pi * (r **2)
    return circle_area

def compute_area_retangle(l, w):
    rec_area = l * w
    return rec_area

user = ""
#shape = ""



while user != "yes":

    shape = input("Circle, Square, Rectangle? ").lower()

    if shape == "square":
        sq_side = int(input("What is the side length of the square? "))
        print(compute_area_square(sq_side))

    elif shape == "circle":
        radius = int(input("What is the radius of the circle? "))
        print(compute_area_cirlce(radius))

    elif shape == "rectangle":
        length = int(input("What is the length? "))
        width = int(input("what is the width? "))
        print(compute_area_retangle(length, width))


    else:
        print("Square OR Circle")

    user = input("Would you like to quit? ")