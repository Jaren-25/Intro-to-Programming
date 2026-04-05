#Made by Brother Crosby


import time

print("Hello, let's make scrambled eggs")

# Calculate number of eggs
num_people = int(input("How many people would you like to feed? "))
eggs_per_person = 2
total_eggs = eggs_per_person * num_people
print(f"Let's make a batch of {total_eggs} scrambled eggs.\n")

# Loop until all eggs are added
current_egg = 0
while current_egg < total_eggs:
    print("Crack an egg into the bowl")
    input("(Press Enter to continue)")
    current_egg = current_egg + 1

# Some intermediate steps
print("Add a pinch of salt")
input("(Press Enter to continue)")

print("Whisk the eggs")
input("(Press Enter to continue)")

print("Heat oil in a pan")
input("(Press Enter to continue)")

print("Pour eggs in pan")
input("(Press Enter to continue)")

# Remind the cook to stir the eggs every 5 seconds until they are done
eggs_done = "n"
while eggs_done.lower() != "y":
    print("Gently stir the eggs")
    time.sleep(5)
    eggs_done = input("Are the eggs cooked (y/n)? ")


print("Bon appétit!")

time.sleep(3)

print("I'm sorry, it appears you have burned your eggs.")
print("Next time, don't get distracted by your laptop.")
