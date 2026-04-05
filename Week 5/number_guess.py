import random
secret_num = random.randint(1, 10)
loop = 1

while loop < 10:

    guess = int(input("Guess a number between 1 and 10? "))

    if guess == secret_num:
        print("Yay! You're so smart")
        loop = 11
    elif guess > secret_num:
        print("Not quite, go lower")
        loop = loop + 1
    else:
        print("Go higher")
        loop = loop + 1

if loop == 10:
    print("You lost, too many guesses")