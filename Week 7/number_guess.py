
again = "y"
while again == "y":

    import random

    num = random.randint(1,100)
    #print(num)

    #num = int(input("What is the magic number? "))

    num_guess = 0

    guess_count = 0

    while num_guess != num:
        num_guess = int(input("Guess the number fool! "))

        if num_guess == num:
            print("You guessed it")
            print(f"You took {guess_count} tries to guess it")
            guess_count = guess_count + 1
            again = input("Would you like to play again (y/n) ").lower()
        elif num_guess < num:
            print("Higher")
            guess_count = guess_count + 1
        elif num_guess > num:
            print("Lower")
            guess_count = guess_count + 1



