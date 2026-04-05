
print("Retype the capital word of your choice")
print()
print("You are an intergalactic spy and currently find yourself infiltrating the alien fortress Muth on the planet Xurthur \nAs midnight approaches you slowly sneak up to the walls of Muth ")

choice_1 = input("You wonder if you should SCALE the wall or if you should look for the servant's DOOR that is always on fortresses such as these. ").lower()

if choice_1 == "scale":
    choice_1_1 = input("You start to climb the walls, luckily they are made of rough stone and provide plenty of handholds for your well trained fingers. \nYou stop right before the top and peer over the wall, you see some ailens on patrol walking your direction \nDo you HIDE or FIGHT? ").lower()

    if choice_1_1 == "hide":
        choice_1_1_1 = input("You slide back down the wall holding your breath, a small bit loose of rock under your left foot gives way and you pray that the guards don't hear the faint thuds as it clatters down the wall. \nLuckily the guards are nearing the end of their shift and are thinking more of their beds than intruders. \nYou climb on top of the wall and wonder if you should go follow behind the guards to the LEFT or go RIGHT and hopefully not run into another patrol. ").lower()

        if choice_1_1_1 == "left":
            print("You sneak behind the guards but unfortunatly as they got to the tower at the corner of the wall one of them catches the slightest bit of movement in his peripheral vision and turn around sword coming out of its sheath in one fluid motion. \nYou got caught. \nThanks for playing! ")
        elif choice_1_1_1 == "right":
           choice_1_1_1_1 = input("You turn right and make your way towards a door that leads to the lower floors. You open the door and slither down the spiral steps. You just have to find the communications room to figure out who the aliens have been in cahoots with. Do you stop on the THIRD, SECOND, or FIRST floor?  ").lower()

           if choice_1_1_1_1 == "third":
               print("You open the door and walk straight into the guard room full of guards. \nYou are trapped \nThanks for Playing!")
           elif choice_1_1_1_1 == "second":
               print("You go down the stairs to the second floor and slowly open the door and find a map of the fortress. You tuse it to naviate to the communications hub and find out the aliens have been in cahoots with the Likurs. \nYou completed the mission!")
           elif choice_1_1_1_1 == "first":
               print("""You go down the stairs and exit onto the ground level. As you open the door you find the ailen's commander waiting for you "We've been waiting for you." \nYou got caught! \nThanks for playing! """)
           else:
               print("Hey! Check your spelling and try again!")
        else:
           print("Hey! Check your spelling and try again!")
    elif choice_1_1 == "fight":
        choice_1_2 = input("You jump over the top of the wall and pull out your sword. The guards pulled out their swords and you dispatch them pretty easily. You made a lot of noise though and hear more guards running your way. Do you RUN or FIGHT").lower()

        if choice_1_2 == "fight":
            print("You were too confident and were taken captive \nThanks for playing!")
        elif choice_1_2 == "hide":
            print("You try to run and hide but there is no where for you to hide. You watch as the guards get closer and you find it is not expedient for you to fight at this time")
        else:
           print("Hey! Check your spelling and try again!")
    else:
        print("Hey! Check your spelling and try again!")
elif choice_1 == "door":
    choice_1_2 = input("You go around the back of the fortress and find a door that the servants must use. You find it locked and wonder if you should PICK the lock or KNOCK").lower()

    if choice_1_2 == "knock":
        print("""You knock on the door and a servant dreaily opens it. "Who are you? Guards!" You run away probably to attempt another night. \nThanks for playing!""")
    elif choice_1_2 == "pick":
        choice_1_2_1 = input("You pull out your lockpicks and silently work the lock open. You slip inside a kitchen and see two doors one to the LEFT and one on the RIGHT")


        if choice_1_2_1 == "left":
            print("As you open the door a mound of food falls out and a song from your childhood plays in your head but realize this is a pantry and you just got caught.  \n Thanks for playing!")
        elif choice_1_2_1 == "right":
            print("You open the door and head up to the second floor. You find a map and go to the communications room. They have been in cahoots with the Likurs! \nYou win! Thanks for playing!")
        else:
           print("Hey! Check your spelling and try again!")
    else:
           print("Hey! Check your spelling and try again!")
else:
           print("Hey! Check your spelling and try again!")







