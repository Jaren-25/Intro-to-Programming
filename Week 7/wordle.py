
import random

print("Welcome the the game!")
print()


#word_bank = ["Pizza", "Pesto", "Pasta", "Temple", "Mosiah","Yosemite","lead", "confine","ambition","woman","bare","concrete","me","wrestle","aloof","preach","basic","background","exact","economics","reliance","conversation","execute","kettle","soar","split","curl","irony","die","session","rain","feign","surprise","straw","road","forum","dozen","press","redeem","troop","pull","gift","sacred","ring","cherry","runner","extinct","oven","fabricate","pupil","referral","outfit","history","socialist","corruption","lake" ]
#print(len(word_bank))
#secret_word = word_bank[random.randint(0,55)]
level = " "
secret_word = " "
counter = 0
guess = " "


red = '\033[31;1m'
green = '\033[32;1m'
yellow = '\033[33;1m'
reset = '\033[0m'

while level != "easy" and level != "medium" and level != "hard":
    level = input("Type: EASY, MEDIUM, HARD ").lower()

    if level == "easy":
        easy_bank = ["me","die", "gift", "lake", "pull", "road", "ring", "soar","curl", "feign", "lead", "oven", "rain", "straw", "troop", "woman","aloof", "basic", "dozen", "irony"]
        secret_word = easy_bank[random.randint(0,19)]
        #print(len(easy_bank))
    elif level == "medium":
        medium_bank = ["kettle", "pizza", "pesto", "pasta", "press", "split","cherry", "extinct", "forum", "outfit", "preach", "pupil", "redeem", "runner", "sacred", "temple", "confine", "execute", "exact", "history"]
        secret_word = medium_bank[random.randint(0,19)]
        #print(len(medium_bank))
    elif level == "hard":
        hard_bank = ["wrestle","surprise","ambition", "concrete", "fabricate", "referral", "reliance", "session", "socialist","background", "corruption", "economics","conversation","yosemite","indication", "combination", "salesperson", "intermediate","coincidence","confrontation"]
        secret_word = hard_bank[random.randint(0,19)]
        #print(len(hard_bank))
    else:
        print("Please pick a valid level")



secret_word = secret_word.lower()

#identify the length of the secret word
hintblanks = "_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _"
hint = hintblanks [:len(secret_word)*2]
print(f"Your hint is: {hint.strip()}")

# print("Your hint is: ", end="")
# for hint in secret_word:
#     print("_ ",  end="")

print(f"({len(secret_word)} leters long)")
print()
print()

while guess != secret_word:
    guess = input("What is your guess? ").lower()

    # for sec_letters in secret_word:
    #     print(sec_letters, end="")

    print()

    # for g_letters in guess:
    #     print(g_letters, end="")

    #print()


    if len(guess) != len(secret_word):
        print(f"Sorry, your guess must have the same number of letters as the secret word. You guessed {len(guess)} letter(s) when the word is {len(secret_word)} letters long")
        print()
        counter += 1
    else:

        for j in range(len(secret_word)):
            letter = secret_word[j]
            if guess[j] == secret_word[j]:
                print(f"{green}{letter.upper()}{reset} ",end="")
            elif guess[j] in secret_word:
                #print("the letters have similar")
                print(f"{yellow}{guess[j].lower()}{reset} ", end="")
            else:
                print(f"{red}_{reset} ", end="")

        print()


        if guess == secret_word:
            print("Congrats! That's the answer")
            print()
            counter = counter + 1
            print(f"It took you {counter} guesses")
            print()
        elif guess != secret_word:
            print("That is not correct ")
            print()
            counter = counter + 1