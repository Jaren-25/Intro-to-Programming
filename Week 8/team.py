

word = "Commitmnet"
fav_letter = input("What is your favorite letter? ").lower()

print()

for i in word.lower():
    if i == fav_letter:
        #print(i.upper(), end="")
        print("_", end="")
    else:
        print(i.lower(), end="")

print()

for i in word.lower():
    if i == fav_letter:
        print(i.upper(), end="")
        #print("_", end="")
    else:
        print(i.lower(), end="")