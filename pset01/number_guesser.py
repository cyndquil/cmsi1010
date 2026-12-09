import random


def main():
    secret = random.randint(1, 1000)
    attempts = 0
    prompt = (
        "Guess a number between 1 and 1000 "
        "(or type 'bye' or 'exit' to quit): "
    )

    while True:
        response = input(prompt).strip().lower()
        if response in {"bye", "exit"}:
            print("Goodbye!")
            break

        try:
            guess = int(response)
        except ValueError:
            print("Please enter a valid number.")
            continue

        if not 1 <= guess <= 1000:
            print("Please enter a number between 1 and 1000.")
            continue

        attempts += 1
        if guess < secret:
            print("Too low!")
        elif guess > secret:
            print("Too high!")
        else:
            print("Congratulations! You guessed the number!")
            label = "attempt" if attempts == 1 else "attempts"
            print(f"It took you {attempts} {label}.")
            secret = random.randint(1, 1000)
            attempts = 0


if __name__ == "__main__":
    main()
