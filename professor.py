import random

def main():
    level = get_level()
    score = generate_integer(level)
    print(f"Score: {score}")


def get_level():
    while True:
        try:
            level = int(input("Level: "))
            if 1 <= level <= 3:
                return level
        except ValueError:
            continue


def generate_integer(level):
    score = 0
    for _ in range(10):
        first_integer = random.randint((level-1)*10, level * 10 -1)
        second_integer = random.randint((level-1)*10, level * 10 -1)
        problem = first_integer + second_integer

        attempts = 0
        while attempts < 3:
            try:
                answer = int(input(f"{first_integer} + {second_integer} = "))
                if answer == problem:
                    score += 1
                    break
                else:
                    print("EEE")
                    attempts += 1
            except ValueError:
                print("EEE")
                attempts += 1

        if attempts == 3:
            print(f"{first_integer} + {second_integer} = {problem}")

    return score


if __name__ == "__main__":
    main()

