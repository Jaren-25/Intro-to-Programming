import pygame
"""


"""

# letters = "abcde"
# print (letters[0])

# if "a" in letters:
#     print("The string has an a")
# else:
#     print("That's not in the string")

# name = "Jaren Reed"
# print(name[-1].lower())

# if "eed" in name:
#     print("The string has an eed")


# animals = ["goat", "cow", "sheep"]

# print(animals[-1])

# if "cow" in animals:
#     print("Old McDonald had a cow")

# numbers = [0,1,2,3,4,5]
# print(numbers[3])

# print(len(animals))

# counter = 0
# while counter < len(animals):
#     print(animals[counter])
#     counter += 1

# for animal in animals:
#     print(animal)




#6/11/25

#animals = ["goat", "sheep", "cow"]
animals = "test"

for i in range(len(animals)):
    animal = animals[i]
    print(f"{i + 1} {animal}")


secret_word = "pizza"

for i in secret_word:
    print(i)

pygame.mixer.init()
bell = pygame.mixer.Sound("bell.wav")
#pygame.mixer.Sound.set_volume(1.0)
pygame.mixer.Sound.play(bell)

