
grade = int(input("What is your number grade? "))

if grade >= 90:
    #print("You got an A")
    letter = "A"
elif grade >= 80:
    #print("You got a B")
    letter = "B"
elif grade >= 70:
    #print("You got a C")
    letter ="C"
elif grade >= 60:
    #print("You got a D")
    letter ="D"
else:
    #print("You got a F")
    letter = "F"



print(f"You got a {letter}")


if grade <= 69:
    print("You failed! Try better next time!")
else:
    print("You Passed!")