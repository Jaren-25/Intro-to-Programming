age1 = int(input("Age of the first rider? "))
height1 = int(input("Height of the first rider? "))
second_rider = input("Is there a second rider?(yes/no) ").lower()

# if height1 < 36:
#     print(1)
#     print("You may not ride!")

if second_rider == "no" and age1 >= 18 and height1 >= 62:
    print(2)
    print("You may ride by yourself!")
elif second_rider  == "no" and age1 < 18:
    print(3)
    print("You may not ride!")

if second_rider == "yes":
    age2 = int(input("Age of the second rider? "))
    height2 = int(input("Height of the second rider? "))
    if height2 < 36 and height1 < 36:
        print(4)
        print("You may not ride!")
    elif (age1 >= 18 or age2 >= 18) and height2 >= 36:
        print(5)
        print("You may ride together!")
    else:
        print("You may not ride!")

