import random


def main():
    proflevel = get_level()
    score = 0

    for _ in range(10):
        x = generate_integer(proflevel)
        y = generate_integer(proflevel)
        attempts = 0

        while attempts < 3:
            try:
                guess = int(input(f"{x} + {y} = "))
                if guess != x + y:
                    raise ValueError
                score += 1
                break
            except ValueError:
                print("EEE")
                attempts += 1
                if attempts == 3:
                    print(f"{x} + {y} = {x + y}")

    print(f"Score: {score}")


def get_level():
    while True:
        try:
            level_digit = int(input("Level: "))
            if level_digit in (1, 2, 3):
                return level_digit
        except ValueError:
            pass


def generate_integer(level):
    if level == 1:
        return random.randint(0, 9)
    elif level == 2:
        return random.randint(10, 99)
    elif level == 3:
        return random.randint(100, 999)
    else:
        raise ValueError


if __name__ == "__main__":
    main()