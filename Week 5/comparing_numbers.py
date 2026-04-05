
first_number = float(input("What is the fisrt number? "))
second_number = float(input("What is the second number? "))


if first_number > second_number:
    print("The fist number is greater!")
else:
    print("The fisrt number is not greater!")


if first_number == second_number:
    print("The numbers are equal!")
else:
    print("The numbers are not equal!")


if first_number < second_number:
    print("The second number is greater!")
else:
    print("The second number is not greater!")

print()

favorite_animal = "wolf"

user_animal = input("What is your favorite animal? ").lower()

if favorite_animal == user_animal:
    print("That's my favorite animal too!")
else:
    print("That one is not my favorite :( ")