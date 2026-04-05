friends = []

new_friend = ""

while new_friend != "end":
    new_friend = input("What is your friend's name? ")
    if new_friend != "end":
        friends.append(new_friend)

print("Your friend's names are: ")
for friend in friends:
    print(friend)