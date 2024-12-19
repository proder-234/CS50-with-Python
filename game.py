import random
import sys

while True:
    try:
        level = int(input("Level: "))
        if level > 0:
            break
        else:
            continue
    except ValueError:
        continue

random_number= random.randint(1,level)

while True:
    try:
        guess= int(input("Guess: "))
        if guess > 0:
            if guess < random_number:
                print("Too small!")
            elif guess > random_number:
                print("Too large!")
            else:
                print("Just right!")
                sys.exit()
        else:
            continue

    except ValueError:
        continue
